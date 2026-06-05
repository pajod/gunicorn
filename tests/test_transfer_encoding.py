#
# This file is part of gunicorn released under the MIT license.
# See the NOTICE for more information.

"""Request framing by Transfer-Encoding, the same with every parser:
RFC 9112 section 6.3 (chunked must be the final coding, else 400) and
section 6.1 (a coding the server does not understand: 501)."""

import asyncio

import pytest

from gunicorn.config import Config
from gunicorn.http.errors import InvalidHeader, UnsupportedTransferCoding
from gunicorn.http.parser import RequestParser


def _post(*te_lines, extra=b"", body=b""):
    head = b"POST / HTTP/1.1\r\nHost: a\r\n"
    for te in te_lines:
        head += b"Transfer-Encoding: " + te + b"\r\n"
    return head + extra + b"\r\n" + body


NOT_ENDING_WITH_CHUNKED = {
    "gzip": _post(b"gzip"),
    "deflate": _post(b"deflate"),
    "compress": _post(b"compress"),
    "identity": _post(b"identity"),
    "gzip, identity": _post(b"gzip, identity"),
    "identity, identity": _post(b"identity, identity"),
    "identity, identity": _post(b"identity", b"identity"),
    "identity, identity, identity": _post(b"identity", b"identity, identity"),
    "gzip with Content-Length": _post(b"gzip", extra=b"Content-Length: 3\r\n", body=b"abc"),
}

ENDING_WITH_CHUNKED = {
    "chunked": _post(b"chunked", body=b"1\r\nx\r\n0\r\n\r\n"),
    "gzip, chunked": _post(b"gzip, chunked", body=b"1\r\nx\r\n0\r\n\r\n"),
    "identity, chunked": _post(b"identity, chunked", body=b"1\r\nx\r\n0\r\n\r\n"),
    "identity, identity, chunked": _post(b"identity, identity", b"chunked", body=b"1\r\nx\r\n0\r\n\r\n"),
    "gzip then chunked on two lines": _post(b"gzip", b"chunked", body=b"1\r\nx\r\n0\r\n\r\n"),
}


def _wsgi(raw, parser="python"):
    cfg = Config()
    cfg.set("http_parser", parser)
    req = next(RequestParser(cfg, [raw], None))
    return req.body.read()


@pytest.mark.parametrize("wsgi_parser", ["python", "fast"])
@pytest.mark.parametrize("raw", list(NOT_ENDING_WITH_CHUNKED.values()),
                         ids=list(NOT_ENDING_WITH_CHUNKED))
def test_wsgi_rejects_transfer_encoding_not_ending_with_chunked(wsgi_parser, raw):
    if wsgi_parser == "fast":
        pytest.importorskip("gunicorn_h1c")
    if b"gzip" in raw or b"deflate" in raw or b"compress" in raw:
        with pytest.raises(UnsupportedTransferCoding):
            _wsgi(raw, wsgi_parser)
    else:
        with pytest.raises(InvalidHeader):
            _wsgi(raw, wsgi_parser)


@pytest.mark.parametrize("wsgi_parser", ["python", "fast"])
@pytest.mark.parametrize("raw", list(ENDING_WITH_CHUNKED.values()),
                         ids=list(ENDING_WITH_CHUNKED))
def test_wsgi_accepts_chunked_as_final_coding(wsgi_parser, raw):
    if wsgi_parser == "fast":
        pytest.importorskip("gunicorn_h1c")
    if b"gzip" in raw or b"deflate" in raw or b"compress" in raw:
        with pytest.raises(UnsupportedTransferCoding):
            _wsgi(raw, wsgi_parser)
    else:
        assert _wsgi(raw, wsgi_parser) == b"x"


UNKNOWN_CODINGS = {
    "foo, chunked": _post(b"foo, chunked", body=b"1\r\nx\r\n0\r\n\r\n"),
    "x-gzip, chunked": _post(b"x-gzip, chunked", body=b"1\r\nx\r\n0\r\n\r\n"),
}


@pytest.mark.parametrize("raw", list(UNKNOWN_CODINGS.values()), ids=list(UNKNOWN_CODINGS))
def test_unknown_coding_wsgi_python_is_501(raw):
    from gunicorn.http.errors import UnsupportedTransferCoding
    with pytest.raises(UnsupportedTransferCoding) as excinfo:
        _wsgi(raw, "python")
    assert excinfo.value.code == 501

def test_gunicorn_h1c_unsupported_coding_class_gets_501_on_wsgi(monkeypatch):
    gunicorn_h1c = pytest.importorskip("gunicorn_h1c")
    from gunicorn.http.errors import UnsupportedTransferCoding

    class H1cUnsupportedTransferCoding(gunicorn_h1c.InvalidHeader):
        pass

    def parse_request(*args, **kwargs):
        raise H1cUnsupportedTransferCoding("Unsupported Transfer-Encoding")

    monkeypatch.setattr(gunicorn_h1c, "UnsupportedTransferCoding",
                        H1cUnsupportedTransferCoding, raising=False)
    monkeypatch.setattr(gunicorn_h1c, "parse_request", parse_request)
    with pytest.raises(UnsupportedTransferCoding):
        _wsgi(UNKNOWN_CODINGS["foo, chunked"], "fast")

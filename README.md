<table style="border: none"><tbody style="border: none"><tr style="border: none">
<td style="border: none">

This is an unmaintained fork for **testing & integration**.

* See gunicorn [Upstream Repository](https://github.com/benoitc/gunicorn), [PyPI]( https://pypi.python.org/pypi/gunicorn) and [Docs](https://docs.gunicorn.org)

### License

Gunicorn is released under the MIT License. See the [LICENSE](LICENSE) file for more
details.

### CI

[![CI:packaging](https://github.com/pajod/gunicorn/actions/workflows/packaging.yml/badge.svg)](https://github.com/pajod/gunicorn/actions/workflows/packaging.yml)
[![CI:CodeQL](https://github.com/pajod/gunicorn/actions/workflows/github-code-scanning/codeql/badge.svg)](https://github.com/pajod/gunicorn/actions/workflows/github-code-scanning/codeql)
[![CI:lint](https://github.com/pajod/gunicorn/actions/workflows/lint.yml/badge.svg)](https://github.com/pajod/gunicorn/actions/workflows/lint.yml)
[![CI:tox](https://github.com/pajod/gunicorn/actions/workflows/tox.yml/badge.svg)](https://github.com/pajod/gunicorn/actions/workflows/tox.yml)

</td>
<td style="border: none">

### Notable changes tested in this repository

 * no ASGI support
 * no HTTP2 support
 * no dirty worker
 * no ctl interface
 * no Tornado worker (its was never finished)
 * no daemonize hack
 * no `--casefold-http-method` / `--strip-header-spaces` / `--permit-obsolete-folding`
 * reduced test & docs dependencies
 * dropped Python < 3.10 compatibility
 * no implicit --config=$PWD/gunicorn.conf.py execution

 * [PR #3214: document server hooks](https://github.com/benoitc/gunicorn/pull/3214)
 * [PR #3127: refactor socket wrappers](https://github.com/benoitc/gunicorn/pull/3127)
 * [PR #3124: multiple --reload-extra-file](https://github.com/benoitc/gunicorn/pull/3124)
 * [PR #3134: CI test older dependencies](https://github.com/benoitc/gunicorn/pull/3134)
 * [PR #3191: correct log severity](https://github.com/benoitc/gunicorn/pull/3191)
 * [PR #3197: fix percent-formatting](https://github.com/benoitc/gunicorn/pull/3197)
 * [PR #3201: add type stubs](https://github.com/benoitc/gunicorn/pull/3201)
 * [PR #3210: remove fcntl](https://github.com/benoitc/gunicorn/pull/3210)
 * [PR #3211: CI for 3.13](https://github.com/benoitc/gunicorn/pull/3211)
 * unsubmitted: Updated django example for Django 4.2
 * unsubmitted: New CI job to verify docs are up to date

</tbody>
</tr></tbody></table>

### License

Gunicorn is released under the MIT License. See the [LICENSE](https://github.com/benoitc/gunicorn/blob/master/LICENSE) file for details.

### Status Images

![gunicorn upstream Stats by Repobeats](https://repobeats.axiom.co/api/embed/c1f1846401d9b4913dd9019aead4b1883e954739.svg "Repobeats analytics image")

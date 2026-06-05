#
# This file is part of gunicorn released under the MIT license.
# See the NOTICE for more information.

from gunicorn.http.errors import InvalidRequestLine

# RFC 9112 section 2.2: one empty line before the request line SHOULD be ignored (but is not, in this fork)
request = InvalidRequestLine

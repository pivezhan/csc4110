#!/usr/bin/env python3
"""Shows the built site on this computer:  python3 tools/serve.py [port]"""

import contextlib
import functools
import http.server
import sys
import threading
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / 'docs'


class Quiet(http.server.SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    request_queue_size, daemon_threads = 128, True

    def handle_error(self, request, client_address):
        if not isinstance(sys.exc_info()[1], ConnectionError):  # a visitor may leave before a file has arrived
            super().handle_error(request, client_address)


def serve(port=0):
    """Starts a server for docs/ in the background. Port 0 means any free one."""
    server = Server(('127.0.0.1', port), functools.partial(Quiet, directory=str(DOCS)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


if __name__ == '__main__':
    print(f'http://127.0.0.1:{serve(int(sys.argv[1]) if len(sys.argv) > 1 else 8000).server_port}/  (Ctrl+C stops it)')
    with contextlib.suppress(KeyboardInterrupt):
        threading.Event().wait()

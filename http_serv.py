#!/usr/bin/env python3
"""Minimal HTTP file server with directory listing and CORS."""
import sys, os, json, mimetypes
from http.server import HTTPServer, SimpleHTTPRequestHandler
from datetime import datetime

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('X-Server', 'http-serv/1.0')
        super().end_headers()
    def log_message(self, fmt, *args):
        print(f"[{datetime.now():%H:%M:%S}] {self.address_string()} {fmt%args}")

def serve(port=8000, directory='.', bind='0.0.0.0'):
    os.chdir(directory)
    server = HTTPServer((bind, port), Handler)
    print(f"Serving {os.path.abspath(directory)} on http://{bind}:{port}")
    print("Press Ctrl+C to stop\n")
    try: server.serve_forever()
    except KeyboardInterrupt: print("\nStopped.")

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(description='Minimal HTTP server')
    p.add_argument('-p', '--port', type=int, default=8000)
    p.add_argument('-d', '--directory', default='.')
    p.add_argument('-b', '--bind', default='0.0.0.0')
    args = p.parse_args()
    serve(args.port, args.directory, args.bind)

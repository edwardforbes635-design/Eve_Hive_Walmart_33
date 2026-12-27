"""
Simple local server for printable questionnaires.
Run in background: python3 serve_questionnaires.py
Then open http://localhost:8765/ or it can auto-open.
"""
from http.server import HTTPServer, SimpleHTTPRequestHandler
import webbrowser
import threading
import os
import sys

PORT = 8765
HTML_FILE = "weekly_questionnaires_printable.html"

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/print", "/questionnaires"):
            self.path = "/" + HTML_FILE
        return super().do_GET()

def open_browser():
    url = f"http://localhost:{PORT}/"
    print(f"Opening printable questionnaires at {url}")
    webbrowser.open(url)

def main():
    if not os.path.exists(HTML_FILE):
        print(f"Missing {HTML_FILE}")
        sys.exit(1)
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Serving printable questionnaires on http://localhost:{PORT}/")
    print("Press Ctrl+C to stop.")
    # Auto-open after a short delay
    threading.Timer(0.8, open_browser).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
        server.server_close()

if __name__ == "__main__":
    main()

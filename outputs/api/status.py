"""Simple status endpoint for the Vercel deployment."""
import json
import os
from http.server import BaseHTTPRequestHandler

from school_agent import INDEX


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = json.dumps({
            "pages": len(INDEX["pages"]),
            "updated": INDEX.get("updated"),
            "mode": "AI + retrieval" if os.environ.get("OPENAI_API_KEY") else "source-grounded retrieval",
        }).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_args):
        pass

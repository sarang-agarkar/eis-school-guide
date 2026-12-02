"""Vercel serverless endpoint for the EIS School Guide chat."""
import json
from http.server import BaseHTTPRequestHandler

from school_agent import answer, retrieve


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            size = min(int(self.headers.get("Content-Length", "0")), 8000)
            body = json.loads(self.rfile.read(size))
            question = str(body.get("question", ""))[:1500]
            if not question.strip():
                return self._send({"answer": "Please type a question.", "sources": []}, 400)
            pages = retrieve(question)
            response, sources = answer(question, pages)
            return self._send({"answer": response, "sources": sources})
        except Exception:
            return self._send({
                "answer": "Something went wrong while answering. Please try again.",
                "sources": [],
            }, 500)

    def do_GET(self):
        return self._send({"error": "Use POST to ask a question."}, 405)

    def _send(self, payload, status=200):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_args):
        pass

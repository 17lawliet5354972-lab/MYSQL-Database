import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

DATA_FILE = "/data/messages.json"

def load_messages():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return []

def save_messages(messages):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(messages, f)

class Handler(BaseHTTPRequestHandler):
    def send_json(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self.send_json({"status": "ok"})
        elif self.path == "/api/greeting":
            self.send_json({
                "message": os.environ.get("GREETING", ""),
                "team": os.environ.get("TEAM", ""),
            })
        elif self.path == "/api/messages":
            self.send_json(load_messages())
        else:
            self.send_json({"error": "not found"}, 404)
    def do_POST(self):
        if self.path == "/api/messages":
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            messages = load_messages()
            messages.append(data)
            save_messages(messages)
            self.send_json(data, 201)
        else:
            self.send_json({"error": "not found"}, 404)

print("API listening on port 5000", flush=True)
HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()

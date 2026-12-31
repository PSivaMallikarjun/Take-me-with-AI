"""Local-only interface. Do not expose to the public internet."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from app import analyze

EXAMPLE = {'reviews': ['Good packaging', 'Product expired']}
def run(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return analyze(data["reviews"])

PAGE = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Local workspace</title>
<h1>Local workspace</h1><p>Edit the JSON input and run the operation.</p>
<textarea id="input" rows="14" cols="70"></textarea><p><button id="run">Run</button></p>
<pre id="result" aria-live="polite"></pre>
<script>
const input=document.getElementById('input'), result=document.getElementById('result');
input.value=JSON.stringify(EXAMPLE_PLACEHOLDER,null,2);
document.getElementById('run').onclick=async()=>{
 try {
  const data=JSON.parse(input.value);
  const r=await fetch('/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
  result.textContent=JSON.stringify(await r.json(),null,2);
 } catch(e){result.textContent=String(e)}
};
</script></html>"""

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data, mime):
        self.send_response(status)
        self.send_header("Content-Type",mime)
        self.send_header("Content-Length",str(len(data)))
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("X-Frame-Options","DENY")
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(data)

    def valid_host(self):
        return self.headers.get("Host") in {"127.0.0.1:7860","localhost:7860"}

    def do_GET(self):
        if not self.valid_host() or self.path != "/":
            return self.reply(404,b"Not found","text/plain")
        page=PAGE.replace("EXAMPLE_PLACEHOLDER",json.dumps(EXAMPLE).replace("<","\\u003c"))
        self.reply(200,page.encode(),"text/html; charset=utf-8")

    def do_POST(self):
        origin=self.headers.get("Origin")
        if not self.valid_host() or (origin and origin not in {"http://127.0.0.1:7860","http://localhost:7860"}):
            return self.reply(403,b"Forbidden","text/plain")
        if self.path != "/run" or self.headers.get_content_type() != "application/json":
            return self.reply(400,b"Invalid request","text/plain")
        try:
            n=int(self.headers.get("Content-Length","0"))
            if not 0 < n <= 65536 or self.headers.get("Transfer-Encoding"):
                raise ValueError("Invalid size")
            self.connection.settimeout(5)
            result=run(json.loads(self.rfile.read(n)))
            body=json.dumps({"result":result},allow_nan=False).encode()
            self.reply(200,body,"application/json")
        except (ValueError, KeyError, TypeError, ArithmeticError, SyntaxError, TimeoutError):
            self.reply(400,b'{"error":"Invalid input"}',"application/json")

    def log_message(self,*args):
        pass

if __name__ == "__main__":
    print("Open http://127.0.0.1:7860")
    ThreadingHTTPServer(("127.0.0.1",7860),Handler).serve_forever()

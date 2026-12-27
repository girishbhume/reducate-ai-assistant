"""
webapp.py - the demo screen, using only the Python standard library.

    python webapp.py            then open http://localhost:8000

It serves one page and one JSON endpoint. Every answer shows the page it came from.
"""

import argparse
import json
from urllib.parse import urlsplit
from http.server import BaseHTTPRequestHandler, HTTPServer

import rag

INDEX = rag.get_index("A")

PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><title>Syllabus Assistant</title>
<style>
 body { font-family: -apple-system, Segoe UI, Roboto, Arial, sans-serif; margin: 0;
        background: #f6f7f9; color: #16202c; }
 .wrap { max-width: 860px; margin: 0 auto; padding: 32px 20px 60px; }
 h1 { font-size: 24px; margin: 0 0 4px; }
 .sub { color: #5b6775; font-size: 14px; margin-bottom: 24px; }
 textarea { width: 100%; box-sizing: border-box; height: 76px; padding: 12px 14px; font-size: 15px;
            border: 1px solid #ccd3db; border-radius: 8px; resize: vertical; font-family: inherit; }
 button { margin-top: 10px; background: #1b4dd8; color: #fff; border: 0; border-radius: 8px;
          padding: 10px 22px; font-size: 15px; cursor: pointer; }
 button:disabled { background: #93a5cf; cursor: default; }
 .card { background: #fff; border: 1px solid #e2e7ed; border-radius: 10px; padding: 18px 20px;
         margin-top: 20px; }
 .answer { font-size: 15.5px; line-height: 1.55; white-space: pre-wrap; }
 .meta { font-size: 12.5px; color: #5b6775; margin-top: 10px; }
 .badge { display: inline-block; background: #eef2ff; color: #1b4dd8; border-radius: 20px;
          padding: 2px 10px; font-size: 12px; margin-right: 6px; }
 .src { border-top: 1px solid #eef1f5; padding: 10px 0 2px; font-size: 13.5px; }
 .page { display: inline-block; background: #eef7ee; color: #1d6b32; border-radius: 6px;
         padding: 1px 8px; font-weight: 600; margin-right: 8px; }
 .snip { color: #4a5563; }
 .warn { background: #fff6e5; border-color: #f0d9a8; }
 .examples { font-size: 13px; color: #5b6775; margin-top: 10px; }
 .examples span { cursor: pointer; text-decoration: underline; margin-right: 12px; }
</style></head>
<body><div class="wrap">
 <h1>Document assistant</h1>
 <div class="sub">Runs on this laptop. Model: <b>__MODEL__</b> through Ollama. Every answer cites the page.</div>
 <textarea id="q" placeholder="Ask something about the syllabus document..."></textarea>
 <button id="go" onclick="ask()">Ask</button>
 <div class="examples">
  <span onclick="fill(this)">How many credits does Project Stage II carry?</span>
  <span onclick="fill(this)">What is the hostel fee per year?</span>
  <span onclick="fill(this)">Which topics are in Unit III of Introduction to Data Science?</span>
 </div>
 <div id="out"></div>
</div>
<script>
function fill(el){ document.getElementById('q').value = el.textContent; }
async function ask(){
  const q = document.getElementById('q').value.trim();
  if(!q) return;
  const btn = document.getElementById('go'); btn.disabled = true; btn.textContent = 'Thinking...';
  const out = document.getElementById('out'); out.innerHTML = '';
  try {
    const r = await fetch('/api/ask', {method:'POST', headers:{'Content-Type':'application/json'},
                                       body: JSON.stringify({question:q})});
    const d = await r.json();
    const notFound = /not found in the document/i.test(d.answer);
    const noModel = d.mode.indexOf('extractive') === 0;
    let html = '';
    if (noModel) {
      html += '<div class="card warn"><b>Ollama is not running.</b> This is the passage the search ' +
              'step found, not a model answer. Start Ollama and ask again for the real answer.</div>';
    }
    html += '<div class="card' + (notFound ? ' warn' : '') + '">';
    html += '<div class="answer">' + esc(d.answer) + '</div>';
    html += '<div class="meta"><span class="badge">' + esc(d.mode) + '</span>' +
            '<span class="badge">' + d.latency + ' s</span>' +
            (d.memory_gb ? '<span class="badge">' + d.memory_gb + ' GB model RAM</span>' : '') +
            'Retrieved ' + d.sources.length + ' passage(s)</div>';
    if (d.sources.length) {
      html += '<div style="margin-top:14px;font-size:12.5px;color:#5b6775">PAGES USED</div>';
      for (const s of d.sources) {
        html += '<div class="src"><span class="page">page ' + s.page + '</span>' +
                '<span class="snip">' + esc(s.snippet) + '...</span></div>';
      }
    }
    html += '</div>';
    out.innerHTML = html;
  } catch(e) {
    out.innerHTML = '<div class="card warn">Request failed: ' + esc(String(e)) + '</div>';
  }
  btn.disabled = false; btn.textContent = 'Ask';
}
function esc(s){ return String(s).replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])); }
document.getElementById('q').addEventListener('keydown', e => {
  if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) ask();
});
// opening the page with ?q=... runs that question straight away, useful for a demo or a bookmark
const preset = new URLSearchParams(location.search).get('q');
if (preset) { document.getElementById('q').value = preset; ask(); }
</script></body></html>
"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="text/html; charset=utf-8"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path in ("/", "/index.html"):
            self._send(200, PAGE.replace("__MODEL__", rag.DEFAULT_MODEL))
        else:
            self._send(404, "not found")

    def do_POST(self):
        if urlsplit(self.path).path != "/api/ask":
            self._send(404, "not found")
            return
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length) or b"{}")
        result = rag.answer(body.get("question", ""), index=INDEX)
        self._send(200, json.dumps(result), "application/json")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8000)
    args = p.parse_args()
    print("Open http://localhost:%d" % args.port)
    HTTPServer(("127.0.0.1", args.port), Handler).serve_forever()

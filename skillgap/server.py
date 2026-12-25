"""Web UI + JSON API using only http.server. Run: python -m skillgap.server"""
from __future__ import annotations
import argparse, json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .analyzer import analyze
from .roles import all_skills, list_roles

HTML = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>SkillGap AI</title>
<style>body{font-family:system-ui,sans-serif;max-width:880px;margin:2rem auto;padding:0 1rem;background:#0f172a;color:#e2e8f0}
select,textarea{width:100%;box-sizing:border-box;padding:.7rem;border-radius:8px;border:1px solid #334155;background:#1e293b;color:#e2e8f0}
button{background:#a78bfa;border:0;padding:.7rem 1.2rem;border-radius:8px;font-weight:700;cursor:pointer;margin-top:.6rem}
.chips label{display:inline-block;background:#1e293b;border:1px solid #334155;border-radius:999px;padding:.3rem .7rem;margin:.2rem;cursor:pointer}
.card{background:#1e293b;border:1px solid #334155;border-radius:12px;padding:1rem;margin-top:1rem}
.bar{height:14px;background:#334155;border-radius:999px;overflow:hidden}.bar i{display:block;height:100%;background:#34d399}
small{color:#94a3b8}</style></head><body>
<h1>🎯 SkillGap AI</h1><p>Pick your target role and current skills — get a match score, gap report, and learning roadmap.</p>
<label>Target role</label><select id="role"></select>
<h3>Your skills</h3><div class="chips" id="chips"></div>
<textarea id="extra" rows="2" placeholder="Or type extra skills, comma-separated (e.g. ml, sklearn, aws)"></textarea>
<button onclick="run()">Analyse my gap</button><div id="out"></div>
<script>
const $=id=>document.getElementById(id);
async function init(){const d=await (await fetch('/api/roles')).json();
 $('role').innerHTML=d.roles.map(r=>'<option>'+r.name+'</option>').join('');
 $('chips').innerHTML=d.skills.map(s=>'<label><input type="checkbox" value="'+s+'"> '+s+'</label>').join('');}
async function run(){const skills=[...document.querySelectorAll('#chips input:checked')].map(i=>i.value);
 if($('extra').value.trim())skills.push(...$('extra').value.split(','));
 const r=await fetch('/api/analyze',{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({role:$('role').value,skills})});const d=await r.json();
 if(!r.ok){$('out').innerHTML='<div class="card">⚠️ '+d.error+'</div>';return;}
 let h='<div class="card"><h2>'+d.match_percent+'% match — '+d.role+'</h2><div class="bar"><i style="width:'+d.match_percent+'%"></i></div><p>'+d.verdict+'</p><small>Estimated time to close all gaps: ~'+d.estimated_weeks+' weeks</small></div>';
 h+='<div class="card"><b>✅ Matched:</b> '+(d.matched.map(m=>m.skill).join(', ')||'none yet')+'</div>';
 h+='<div class="card"><b>🔍 Top gaps (priority order):</b><ul>'+d.gaps.map(g=>'<li>'+g.skill+' <small>weight '+g.weight+'/5 · ~'+g.weeks+' wks · '+g.resources.join(', ')+'</small></li>').join('')+'</ul></div>';
 for(const p of d.roadmap)h+='<div class="card"><b>'+p.phase+'</b> <small>(~'+p.weeks+' weeks)</small><ul>'+p.skills.map(s=>'<li>'+s.suggestion+'</li>').join('')+'</ul></div>';
 $('out').innerHTML=h;}
init();
</script></body></html>"""

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode() if ctype.startswith("text") else json.dumps(body).encode()
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/": self._send(200, HTML, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, {"status": "ok", "service": "skillgap-ai"})
        elif self.path == "/api/roles": self._send(200, {"roles": list_roles(), "skills": all_skills()})
        else: self._send(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/api/analyze": return self._send(404, {"error": "not found"})
        try:
            length = int(self.headers.get("Content-Length") or 0)
            payload = json.loads(self.rfile.read(length) or b"{}")
            report = analyze(payload.get("skills", []), payload.get("role", ""))
            self._send(200, report.to_dict())
        except (ValueError, json.JSONDecodeError) as exc:
            self._send(400, {"error": str(exc)})
    def log_message(self, *args): pass

def main(argv=None):
    p = argparse.ArgumentParser(description="SkillGap AI web server")
    p.add_argument("--host", default="127.0.0.1"); p.add_argument("--port", type=int, default=8001)
    args = p.parse_args(argv)
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"SkillGap AI running at http://{args.host}:{args.port}  (Ctrl+C to stop)")
    try: server.serve_forever()
    except KeyboardInterrupt: pass

if __name__ == "__main__": main()

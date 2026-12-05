import json, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util, os
LAMBDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lambda")
sys.path.insert(0, LAMBDA)
sys.dont_write_bytecode = True
# Always test with the placeholder settings, never a real config.py
spec = importlib.util.spec_from_file_location("config", os.path.join(LAMBDA, "config.example.py"))
config = importlib.util.module_from_spec(spec)
spec.loader.exec_module(config)
sys.modules["config"] = config
import petlibro, lambda_function as lf

state = {}
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        state["calls"].append((self.path, body, self.headers.get("token")))
        m = state["mode"]
        if self.path.endswith("login"): out = {"code":1,"msg":"bad password"} if m=="badpw" else {"code":0,"data":{"token":"T"}}
        elif self.path.endswith("list"): out = {"code":0,"data":[{"deviceSn":"A1"}]+([{"deviceSn":"B2"}] if m=="two" else [])}
        else:
            if m=="slow": time.sleep(1)
            out = {"code":5,"msg":"offline"} if m=="offline" else {"code":0}
        try:
            self.send_response(200); self.end_headers(); self.wfile.write(json.dumps(out).encode())
        except BrokenPipeError: pass
srv = ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
petlibro.BASE_URL = "http://127.0.0.1:%d" % srv.server_port
petlibro.TIMEOUT = 0.5

def say(slot, mode="ok"):
    state.update(mode=mode, calls=[])
    intent = {"name":"FeedIntent","confirmationStatus":"NONE","slots":{"rounds":{"name":"rounds","confirmationStatus":"NONE", **({"value":slot} if slot else {})}}}
    ev = {"version":"1.0","session":{"new":True,"sessionId":"s","application":{"applicationId":"a"},"user":{"userId":"u"}},
          "context":{"System":{"application":{"applicationId":"a"},"user":{"userId":"u"},"device":{"deviceId":"d","supportedInterfaces":{}}}},
          "request":{"type":"IntentRequest","requestId":"r","timestamp":"2026-12-04T00:00:00Z","locale":"en-US","intent":intent}}
    r = lf.lambda_handler(ev,None)["response"]
    feeds = [c for c in state["calls"] if c[0].endswith("manualFeeding")]
    print(mode, slot, "| feeds:", [(f[1]["deviceSn"],f[1]["grainNum"],f[2]) for f in feeds], "|", r["outputSpeech"]["ssml"])
    return len(feeds)

assert say("6")==1
assert say("1")==1
for bad in ["60","0","?",None]: assert say(bad)==0
assert say("3","badpw")==0
assert say("3","two")==0
assert say("3","offline")==1
assert say("3","slow")==1
print("ALL PASSED")

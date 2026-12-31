import argparse, json, pathlib, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import make_record, load_records, send, replay, verify
def serve(port, log):
    class H(BaseHTTPRequestHandler):
        def _handle(self):
            body=self.rfile.read(int(self.headers.get("Content-Length") or 0))
            rec=make_record(self.command,self.path,self.headers,body)
            with open(log,"a") as f: f.write(json.dumps(rec)+"\n")
            print(self.command,self.path,len(body),"bytes")
            payload=b'{"ok":true}'; self.send_response(200)
            self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(payload)
        do_GET=do_POST=do_PUT=do_PATCH=do_DELETE=_handle
        def log_message(self,*a): pass
    print(f"listening on http://localhost:{port}  logging to {log}")
    HTTPServer(("127.0.0.1",port),H).serve_forever()
def main(argv=None):
    ap=argparse.ArgumentParser(prog="webhook-tester"); sub=ap.add_subparsers(dest="cmd",required=True)
    s=sub.add_parser("serve"); s.add_argument("--port",type=int,default=8787); s.add_argument("--log",default="webhooks.jsonl")
    i=sub.add_parser("inspect"); i.add_argument("log"); i.add_argument("--index",type=int)
    r=sub.add_parser("replay"); r.add_argument("log"); r.add_argument("--index",type=int,default=0); r.add_argument("--to",required=True)
    v=sub.add_parser("verify"); v.add_argument("--secret",required=True); v.add_argument("--signature",required=True); v.add_argument("--body-file",required=True)
    d=sub.add_parser("send"); d.add_argument("url"); d.add_argument("--data",default="{}"); d.add_argument("--secret")
    a=ap.parse_args(argv)
    if a.cmd=="serve": serve(a.port,a.log); return 0
    if a.cmd=="inspect":
        recs=load_records(a.log)
        print(json.dumps(recs[a.index] if a.index is not None else recs,indent=2)); return 0
    if a.cmd=="replay":
        status,body=replay(load_records(a.log)[a.index],a.to); print(status,body[:500]); return 0 if status<400 else 1
    if a.cmd=="verify":
        ok=verify(pathlib.Path(a.body_file).read_bytes(),a.secret,a.signature)
        print("valid" if ok else "INVALID"); return 0 if ok else 1
    status,body=send(a.url,a.data,secret=a.secret); print(status,body[:500]); return 0 if status<400 else 1
if __name__=="__main__": sys.exit(main())

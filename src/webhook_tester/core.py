import hashlib, hmac, json, time, urllib.request
def sign(body, secret):
    if isinstance(body,str): body=body.encode()
    return "sha256="+hmac.new(secret.encode(),body,hashlib.sha256).hexdigest()
def verify(body, secret, signature):
    return hmac.compare_digest(sign(body,secret), signature.strip())
def make_record(method,path,headers,body):
    return {"time":time.time(),"method":method,"path":path,"headers":dict(headers),
            "body":body.decode(errors="replace") if isinstance(body,bytes) else body}
def load_records(path):
    return [json.loads(l) for l in open(path).read().splitlines() if l.strip()]
def send(url, body, headers=None, secret=None, timeout=15):
    if isinstance(body,(dict,list)): body=json.dumps(body)
    data=body.encode() if isinstance(body,str) else body
    h={"Content-Type":"application/json",**(headers or {})}
    if secret: h["X-Signature"]=sign(data,secret)
    req=urllib.request.Request(url,data=data,method="POST",headers=h)
    try:
        with urllib.request.urlopen(req,timeout=timeout) as r: return r.status, r.read().decode(errors="replace")
    except urllib.error.HTTPError as e: return e.code, e.read().decode(errors="replace")
def replay(record, to_url):
    return send(to_url, record.get("body",""),
                {k:v for k,v in record.get("headers",{}).items()
                 if k.lower() not in ("host","content-length","content-type")})

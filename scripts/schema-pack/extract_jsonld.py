"""Extract JSON-LD blocks from downloaded pages. Usage: python3 -I extract_jsonld.py DIR/pages OUT.json"""
import sys, os, re, json
d, out = sys.argv[1], sys.argv[2]
res = {}
for f in sorted(os.listdir(d)):
    h = open(os.path.join(d, f), encoding="utf-8", errors="replace").read()
    blocks = re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
    parsed = []
    for b in blocks:
        try: parsed.append(json.loads(b))
        except Exception as e: parsed.append({"_invalid": b[:300]})
    res[f] = parsed
json.dump(res, open(out, "w"), indent=1)
for f, p in res.items():
    print(f, [ (x.get("@type") if isinstance(x, dict) else "list") for x in p])

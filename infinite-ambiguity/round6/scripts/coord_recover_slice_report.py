import json,sys
src="/private/tmp/claude-501/-Users-shoru-Desktop-Exp/6bd41a46-3526-426e-b505-057b7e749811/tasks/a365f7aad477ad498.output"
best=None
def walk(o):
    global best
    if isinstance(o,dict):
        if o.get("type")=="tool_use":
            i=o.get("input") or {}
            fp=str(i.get("file_path",""))
            if fp.endswith("reports/slice.md"):
                c=i.get("content")
                if isinstance(c,str) and (best is None or len(c)>len(best)): best=c
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for line in open(src,errors="replace"):
    line=line.strip()
    if not line: continue
    try: walk(json.loads(line))
    except Exception: pass
if best is None: print("NOT FOUND"); sys.exit(1)
open("/Users/shoru/Desktop/Exp/Primitive-words-problem-/infinite-ambiguity/round6/reports/slice.md","w").write(best)
print("recovered bytes:",len(best))
print("first line:",best.split("\n")[0][:120])

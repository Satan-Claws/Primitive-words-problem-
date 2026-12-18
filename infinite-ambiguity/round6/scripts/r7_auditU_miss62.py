import sys
from r7_auditU_check import delta, min_positions, excursions_from, captype, primitive
ws=[]
for f in sys.argv[1:]:
    ws += [l.strip() for l in open(f) if l.strip()]
print("count", len(ws), "lengths", sorted({len(w) for w in ws}))
print("all primitive:", all(map(primitive,ws)), "all balanced:", all(delta(w)==0 for w in ws))
from collections import Counter
rs = Counter()
ok = {C:0 for C in (2,3,4,5,6,7,8,10**9)}
for w in ws:
    P = min_positions(w); e = excursions_from(w, P[0]); rs[len(e)]+=1
    assert len(e)==len(P)
    for C in ok:
        if primitive(captype(e,C)): ok[C]+=1
print("r histogram:", dict(sorted(rs.items())))
print("primitive capped type word:", {('inf' if C>100 else C):v for C,v in sorted(ok.items())})

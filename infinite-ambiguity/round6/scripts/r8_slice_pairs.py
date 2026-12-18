# r8 "slice": enumerate all equality patterns of (z_1..z_6) in Q n R6 and test,
# for each, whether some (square-pair, cube-pair) certificate combination is
# non-crossing and block-disjoint.  Answer: none ever is (Lemma X), and exactly
# one pattern -- (x,x,y,x,y,y) -- has no non-crossing combination at all.
import itertools
from itertools import product

S_PAIRS=[(1,4),(2,5),(3,6)]
C_PAIRS=[(1,3),(3,5),(2,4),(4,6)]

def partitions(n):
    # restricted growth strings
    def rec(i,maxv,cur):
        if i==n: yield tuple(cur); return
        for v in range(maxv+2):
            cur.append(v); yield from rec(i+1,max(maxv,v),cur); cur.pop()
    yield from rec(0,-1,[])

def cross(a,b):
    (i,j),(k,l)=a,b
    return (i<k<j<l) or (k<i<l<j)
def shares(a,b):
    return len(set(a)&set(b))>0

hard=[]
tot=0
for rgs in partitions(6):
    lab=lambda i: rgs[i-1]
    MS=[p for p in S_PAIRS if lab(p[0])!=lab(p[1])]
    MC=[p for p in C_PAIRS if lab(p[0])!=lab(p[1])]
    if not MS or not MC: continue
    tot+=1
    combos=[(s,c) for s in MS for c in MC]
    clean=[(s,c) for (s,c) in combos if not cross(s,c) and not shares(s,c)]
    nested_shared=[(s,c) for (s,c) in combos if not cross(s,c) and shares(s,c)]
    if not clean:
        hard.append((rgs,MS,MC,nested_shared))
print("patterns in L6:",tot)
print("with a clean (non-crossing, disjoint) combo:",tot-len(hard))
print("without:",len(hard))
# among hard, how many have NO non-crossing combo at all
none_nc=[h for h in hard if not h[3]]
print("with no non-crossing combo at all:",len(none_nc))
for h in none_nc[:40]:
    print("  rgs",h[0],"MS",h[1],"MC",h[2])

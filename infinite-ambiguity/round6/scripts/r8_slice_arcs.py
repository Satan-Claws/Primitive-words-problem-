# r8 "slice": position-level crossing check on the hard family H = {x x y x y y}.
# For |x|=|y|=m the square certificates are the i with w[i] != w[i+n/2],
# the cube certificates the j with w[j] != w[j+n/3].  Verify that every
# (square arc, cube arc) pair interleaves (crosses), for all x,y in a(ab+)+.
import itertools
def blocks(L):
    out=[]
    for k in range(1,L):
        rem=L-1-k
        if rem<k: continue
        for comp in itertools.combinations(range(1,rem),k-1):
            cuts=(0,)+comp+(rem,)
            out.append('a'+''.join('a'+'b'*(cuts[t+1]-cuts[t]) for t in range(k)))
    return out
def crosses(a,b):
    (i,j),(k,l)=a,b
    return (i<k<j<l) or (k<i<l<j)
tot=0; viol=0; nocert=0
for m in range(3,10):
    B=blocks(m)
    for x,y in itertools.product(B,repeat=2):
        if x==y: continue
        w=x+x+y+x+y+y; n=len(w); tot+=1
        sq=[(i,i+n//2) for i in range(n//2) if w[i]!=w[i+n//2]]
        cu=[(j,j+n//3) for j in range(2*n//3) if w[j]!=w[j+n//3]]
        if not sq or not cu: nocert+=1; continue
        if any(not crosses(s,c) for s in sq for c in cu): viol+=1
print("H-words tested:",tot,"  pairs with a non-crossing certificate pair:",viol,
      "  words missing a certificate:",nocert)

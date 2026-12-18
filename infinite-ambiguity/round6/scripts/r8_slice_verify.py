# r8 "slice": brute-force check of  Q n R6 = {z_1..z_6 : not(z_1=z_4,z_2=z_5,z_3=z_6)
# and not(z_1=z_3=z_5, z_2=z_4=z_6)}  over every word of R6=(a(ab+)+)^6 of length <= 30,
# plus a census of the hard core (block-length vector in V_2 u V_3).
import itertools
def blocks(L):
    out=[]
    for k in range(1,L):
        rem=L-1-k
        if rem<k: continue
        for comp in itertools.combinations(range(1,rem),k-1):
            cuts=(0,)+comp+(rem,)
            ms=[cuts[i+1]-cuts[i] for i in range(k)]
            out.append('a'+''.join('a'+'b'*m for m in ms))
    return out
def primitive(w):
    n=len(w)
    return all(not(n%d==0 and w==w[:d]*(n//d)) for d in range(1,n))

MAX=30
cache={L:blocks(L) for L in range(3,MAX+1)}
tot=0;bad=0;inQ=0;hard=0;easy=0
VS=lambda l:(l[0]==l[3] and l[1]==l[4] and l[2]==l[5])
VC=lambda l:(l[0]==l[2]==l[4] and l[1]==l[3]==l[5])
for lens in itertools.product(range(3,MAX+1),repeat=6):
    if sum(lens)>MAX: continue
    for combo in itertools.product(*[cache[L] for L in lens]):
        w=''.join(combo); tot+=1
        prim=primitive(w)
        u=combo
        S=(u[0]==u[3] and u[1]==u[4] and u[2]==u[5])
        C=(u[0]==u[2]==u[4] and u[1]==u[3]==u[5])
        if prim!=((not S) and (not C)): bad+=1
        if prim:
            inQ+=1
            if VS(lens) or VC(lens): hard+=1
            else: easy+=1
print("R6 words |w|<=%d: %d, mismatches %d"%(MAX,tot,bad))
print("in Q: %d ; length-vector in E_6 (free): %d ; hard core (len vec in V_S u V_C): %d"%(inQ,easy,hard))
# the xxyxyy family
cnt=0
for m in range(3,8):
    B=cache[m]
    for x in B:
        for y in B:
            if x==y: continue
            w=x+x+y+x+y+y
            cnt+=1
            assert primitive(w), (x,y)
print("xxyxyy with |x|=|y|=m<=7, x!=y: %d words, all primitive and in R6: OK"%cnt)

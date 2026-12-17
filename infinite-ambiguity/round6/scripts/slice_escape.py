# Two-scale escape construction, exact rational arithmetic.
# h = 1. Given g in Z_{>0}^n and delta not in W_n, build a stratified flag.
import sys, random
from fractions import Fraction as F

def divisors_primes(n):
    ps=[];m=n;d=2
    while d*d<=m:
        if m%d==0:
            ps.append(d)
            while m%d==0: m//=d
        d+=1
    if m>1: ps.append(m)
    return ps

def nullspace(rows, n):
    # rows: list of lists of Fractions, length n. return basis of nullspace over Q
    M=[r[:] for r in rows]
    piv=[]; r=0
    for c in range(n):
        p=None
        for i in range(r,len(M)):
            if M[i][c]!=0: p=i;break
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        inv=F(1,1)/M[r][c]
        M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(n) if c not in piv]
    basis=[]
    for fc in free:
        v=[F(0)]*n; v[fc]=F(1)
        for i,c in enumerate(piv):
            v[c]=-M[i][fc]
        basis.append(v)
    return basis

def An_constraints(n):
    rows=[]
    for p in divisors_primes(n):
        D=n//p
        for i in range(D):
            r=[F(0)]*n
            for t in range(p): r[(i+t*D)%n]+=1
            rows.append(r)
    return rows

def W_n_contains(delta,n):
    # delta in W_n  <=> f(delta)=0 for all f in A_n
    rows=An_constraints(n)
    B=nullspace(rows,n)
    return all(sum(b[i]*delta[i] for i in range(n))==0 for b in B)

def build_once(n, g, delta, rng, co=None):
    rows=An_constraints(n)
    rows.append([F(x) for x in g])
    B=nullspace(rows,n)
    if not B: return ('no-f-space',None)
    # random f in B with f(delta) != 0
    f=None
    for _ in range(40):
        co=[rng.randint(-10**6,10**6) for _ in B]
        cand=[sum(c*b[i] for c,b in zip(co,B)) for i in range(n)]
        if any(x!=0 for x in cand) and sum(cand[i]*delta[i] for i in range(n))!=0:
            f=cand;break
    if f is None: return ('no-f',None)
    Z=[i for i in range(n) if f[i]==0]
    # cycle lemma: rotate so all prefix sums >= 0
    rot=None
    for s in range(n):
        tot=F(0); ok=True
        for k in range(n):
            tot+=f[(s+k)%n]
            if tot<0: ok=False;break
        if ok: rot=s;break
    assert rot is not None
    ff=[f[(rot+k)%n] for k in range(n)]
    # LIFO matching: positives push, negatives pop; zeros become singletons
    stack=[]; edges={}
    for i in range(n):
        if ff[i]==0: continue
        if ff[i]>0: stack.append([i,ff[i]])
        else:
            need=-ff[i]
            while need>0:
                j,av=stack[-1]
                take=min(av,need)
                edges[(j,i)]=edges.get((j,i),F(0))+take
                need-=take; av-=take
                if av==0: stack.pop()
                else: stack[-1][1]=av
    assert not stack
    # non-crossing check (in rotated linear order)
    E=list(edges)
    for (a,b) in E:
        for (c,d) in E:
            if a<c<b<d: return ('crossing',None)
    # connectivity
    par=list(range(n))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]];x=par[x]
        return x
    for (a,b) in E:
        ra,rb=find(a),find(b)
        if ra!=rb: par[ra]=rb
    nz=[i for i in range(n) if ff[i]!=0]
    comps=len({find(i) for i in nz})
    # bridge consecutive components with adjacent-in-nz chords of opposite sign
    bridges=[]
    for k in range(len(nz)-1):
        a,b=nz[k],nz[k+1]
        if find(a)!=find(b) and ff[a]*ff[b]<0:
            bridges.append((a,b)); par[find(a)]=find(b)
    comps2=len({find(i) for i in nz})
    # P vectors in ROTATED coords: chord (a,b) -> |ff[b]| e_a + |ff[a]| e_b   (in ker ff)
    P=[]
    for (a,b) in E:
        v=[F(0)]*n; v[a]=abs(ff[b]); v[b]=abs(ff[a]); P.append(v)
        assert sum(v[i]*ff[i] for i in range(n))==0
    # check 1 in relint cone(P): mu_e = nu_e/(|ff a||ff b|) > 0, sum = 1
    chk=[F(0)]*n
    for (a,b),nu in edges.items():
        mu=nu/(abs(ff[a])*abs(ff[b]))
        assert mu>0
        chk[a]+=mu*abs(ff[b]); chk[b]+=mu*abs(ff[a])
    for i in [j for j in range(n) if ff[j]==0]: chk[i]=F(1)
    if any(c!=1 for c in chk): return ('one-fail',None)
    # rank of P
    P2=[p[:] for p in P]
    for (a,b) in bridges:
        v=[F(0)]*n; v[a]=abs(ff[b]); v[b]=abs(ff[a]); P2.append(v)
    for i in [j for j in range(n) if ff[j]==0]:
        v=[F(0)]*n; v[i]=F(1); P2.append(v); chk[i]+=1
    rk=len(nullspace([[p[i] for i in range(n)] for p in P2],n))
    rank=n-rk
    gg=[g[(rot+k)%n] for k in range(n)]
    gin = all(sum(b[i]*gg[i] for i in range(n))==0 for b in nullspace([[p[i] for i in range(n)] for p in P2],n))
    return ("ok",(comps2 if not bridges else 99,rank,gin))

def build(n,g,delta,rng):
    best=None
    for _ in range(8):
        st,info=build_once(n,g,delta,rng)
        if st=='ok' and info[0]==1 and info[1]==n-1 and info[2]: return ('ok',info)
        best=(st,info)
    return ('retry-exhausted',best)

def run(n,trials=40,seed=1):
    rng=random.Random(seed)
    stats={}
    for _ in range(trials):
        g=[rng.randint(1,9) for _ in range(n)]
        delta=[rng.randint(0,4) for _ in range(n)]
        if W_n_contains(delta,n): continue
        st,info=build(n,g,delta,rng)
        key=st if st!='ok' else ('ok','comps=%d'%info[0],'rank=n-1' if info[1]==n-1 else 'rank=%d'%info[1],'g_in_span' if info[2] else 'g_OUT')
        stats[key]=stats.get(key,0)+1
    return stats

for n in [6,10,12,15,30,42,210]:
    t = 20 if n<100 else 4
    print(n, run(n,t))

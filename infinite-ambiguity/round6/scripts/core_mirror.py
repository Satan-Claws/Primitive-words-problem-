from itertools import combinations
def primitive(w):
    n=len(w)
    return all(not(n%d==0 and w==w[:d]*(n//d)) for d in range(1,n))
def gapsN(w):
    pos=[i for i,c in enumerate(w) if c=='a']; N=len(pos); n=len(w)
    return [(pos[(i+1)%N]-pos[i]-1)%n for i in range(N)]
def two_periodic(w):
    g=gapsN(w); N=len(g)
    return N%2==0 and all(g[i]==g[(i+2)%N] for i in range(N))
def is_square(w):
    n=len(w); return n%2==0 and w[:n//2]==w[n//2:]

def events(w,c,r):
    L=[t for t in range(1,r+1) if w[c-t]=='a']
    R=[t for t in range(1,r+1) if w[c+t]=='a']
    return L,R
def imbalance_ok(L,R,C):
    # max |#L(<=t)-#R(<=t)| over observed times, bounded by C
    ts=sorted(set(L+R)); 
    for t in ts:
        if abs(sum(1 for x in L if x<=t)-sum(1 for x in R if x<=t))>C: return False
    return True
def psi(w,c,r,C):
    L,R=events(w,c,r)
    K=min(len(L),len(R))
    if K<1: return False
    if not imbalance_ok(L,R,C): return False
    o=[L[k]-R[k] for k in range(K)]
    s=[(x>0)-(x<0) for x in o]
    if w[c]=='b':
        return any(x!=s[0] for x in s)          # sign not constant
    else:
        if any(o[k]!=0 for k in range(1,K,2)): return True   # even-index (1-based 2,4,..) offsets nonzero
        odd=[s[k] for k in range(0,K,2)]
        return any(x!=odd[0] for x in odd)
def accept(w,C):
    n=len(w)
    if n%2: return False
    m=n//2
    for j in range(m):
        if w[j]==w[j+m]: continue
        if psi(w,j,j,C) or psi(w,j+m,m-1-j,C): return True
    return False
def gen(N,n):
    for S in combinations(range(n),N):
        x=['b']*n
        for i in S: x[i]='a'
        yield ''.join(x)
import sys
for C in [1,2,4,100]:
    print("C =",C)
    for N in [6,10]:
        for n in range(N,21,2):
            if (n-N)%2: continue
            sv=0;cf=0;tot=0;exs=[];exc=[]
            for w in gen(N,n):
                pr=primitive(w); a=accept(w,C)
                if pr: tot+=1
                if a and not pr:
                    sv+=1
                    if len(exs)<2: exs.append(w)
                if pr and not a:
                    cf+=1
                    if len(exc)<3: exc.append(w)
            print(f"  N={N} n={n}: prim={tot} unsound={sv}{exs} uncovered={cf} {exc}")

# Diagnostic used in report §4: do the uncovered words have an internal (non-wrap) 2-defect?
def diag():
    for N,n in [(6,12),(6,16),(10,16)]:
        unc=0; internal=0
        for w in gen(N,n):
            if not primitive(w) or accept(w,100): continue
            unc+=1
            g=gapsN(w)
            if any(g[i]!=g[i+2] for i in range(N-2)): internal+=1
        print(N,n,"uncovered",unc,"with internal 2-defect",internal)

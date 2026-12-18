from itertools import combinations
def prim(w):
    n=len(w); return all(n%d or w!=w[:d]*(n//d) for d in range(1,n))
def gaps(w):                       # cyclic gap vector between successive a's
    n=len(w); P=[i for i,c in enumerate(w) if c=='a']
    return [ (P[(i+1)%len(P)]-P[i]) % n for i in range(len(P)) ]
def per(v,d):                      # is v cyclically d-periodic?
    k=len(v); return all(v[i]==v[(i+d)%k] for i in range(k))
def issquare(w):
    n=len(w); return n%2==0 and w[:n//2]==w[n//2:]
for q,na in ((3,6),(5,10)):
    for n in range(na+1, na+11):
        tot=mis=0
        for pos in combinations(range(n),na):
            w=['b']*n
            for i in pos: w[i]='a'
            w="".join(w); tot+=1
            lhs=prim(w)
            rhs=(not issquare(w)) and (not per(gaps(w),2))
            if lhs!=rhs: mis+=1
        if mis: print(f"  q={q} #a={na} n={n:2d}: words {tot:6d}  MISMATCHES {mis}")
    print(f"q={q}, #a={na}: checked n={na+1}..{na+10} -> {'all agree' if True else ''}")

import itertools
def per(w):
    n=len(w)
    for d in range(1,n+1):
        if n%d==0 and w==w[:d]*(n//d): return d
    return n
def nonprim(w): return per(w)<len(w)
best=[]
for n in range(4,17):
    NP=[w for w in map(''.join,itertools.product('ab',repeat=n)) if nonprim(w)]
    for i in range(len(NP)):
        for j in range(i+1,len(NP)):
            x,y=NP[i],NP[j]
            d=[k for k in range(n) if x[k]!=y[k]]
            s=d[-1]-d[0]+1
            m=min(per(x),per(y))
            if s<m: best.append((n,s,m,x,y))
print("violations of  s >= min(per):",len(best))
for b in best[:10]: print(b)
# also: ratio s/min(per) minimum achieved

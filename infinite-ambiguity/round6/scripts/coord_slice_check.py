P=(1<<61)-1                                  # rank over a large prime field (no numpy here)
def primes(n): return [p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,int(p**.5)+1))]
def totient(n):
    r=n
    for p in primes(n): r-=r//p
    return r
def rank(rows,ncols):
    rows=[r[:] for r in rows]; r=0
    for c in range(ncols):
        piv=next((i for i in range(r,len(rows)) if rows[i][c]%P),None)
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        inv=pow(rows[r][c],P-2,P)
        rows[r]=[x*inv%P for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]%P:
                f=rows[i][c]; rows[i]=[(a-f*b)%P for a,b in zip(rows[i],rows[r])]
        r+=1
        if r==len(rows): break
    return r
print("Lemma S1 framework:  dim (sum_p V_{n/p})^perp  ==  phi(n) ?")
for n in (6,10,12,15,30,42,210):
    rows=[]
    for p in primes(n):
        d=n//p                               # V_{n/p}: vectors of period n/p
        for i in range(d):
            v=[0]*n
            for j in range(i,n,d): v[j]=1
            rows.append(v)
    rk=rank(rows,n)
    print(f"  n={n:4d}: primes {primes(n)}, rank {rk:3d}, n-rank {n-rk:3d}, phi(n) {totient(n):3d}"
          f"  -> {'MATCHES' if n-rk==totient(n) else 'MISMATCH'}")

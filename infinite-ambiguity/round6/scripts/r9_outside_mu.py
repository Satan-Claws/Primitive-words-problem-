from itertools import product
def inL(w,S,R):
    n=len(w); h=n//2
    if w[0]!='1' or w[h]!='0': return False
    for i in S:
        if i<h and w[i]!=w[i+h]: return False
    for r in R:
        if 1<=r<=h-1 and w[h-r]!=w[2*h-r]: return False
    return True
def mu(S,R,maxn):
    for n in range(2,maxn+1,2):
        for d in range(1,n):
            if n%d: continue
            q=n//d
            for x in product('01',repeat=d-1):
                w=('1'+''.join(x))*q
                if inL(w,S,R): return n,w
            for x in product('01',repeat=d-1):          # roots starting with 0
                w=('0'+''.join(x))*q
                if inL(w,S,R): return n,w
    return None,None
for j in range(0,9):
    n,w=mu(set(range(1,j+1)),set(),6*j+8)
    print(f"j={j:2d}  mu={n}  predicted {6*(j+1)}  witness {w}")

import random,math
random.seed(11)
def prim(w):
    n=len(w); return all(n%d or w!=w[:d]*(n//d) for d in range(1,n))
def cyc(w,k):
    n=len(w); d=w+w; return [d[i:i+k] for i in range(n)]
def unique_factor(w,k):
    f=cyc(w,k); return any(f.count(x)==1 for x in f)
trials=vb=vc=unsound=0
for _ in range(60000):
    n=random.choice([20,24,32,40]); k=max(2,int(math.log2(n))+1)
    w="".join(random.choice("ab") for _ in range(n))
    f=cyc(w,k)
    if len(set(f))!=len(f): continue                      # hypothesis: w in AD_k
    r=random.randint(1,4)
    starts=random.sample(range(n),r)
    wp=""; marks=[]
    for c in starts:                                       # r cyclic blocks of w
        L=random.randint(k,max(k,n//2))
        marks.append((len(wp),L)); wp+=(w+w)[c:c+L]
        for _ in range(random.randint(0,3)): wp+=random.choice("ab")   # fresh letters
    npr=len(wp)
    if npr<2*k: continue
    trials+=1
    P=[i for i in range(npr) if any(s<=i and i+k<=s+L for s,L in marks)]
    mu=npr-sum(L for _,L in marks)
    if len(P) < npr-mu-r*(k-1): vb+=1                      # the counting bound
    if 2*len(P)>npr:
        if not unique_factor(wp,k): vc+=1                  # the conclusion
        elif not prim(wp): unsound+=1                      # and hence primitivity
print(f"Lemma UF-R, {trials} random surgeries on words in AD_k (k = log2 n + 1):")
print(f"  counting bound |P| >= n' - mu - r(k-1):        violations {vb}")
print(f"  conclusion 2|P| > n'  =>  some factor unique:  violations {vc}")
print(f"  and such w' primitive:                         violations {unsound}")

"""Literal construction check: Cyc(tau_C(M)) built by substitution+rotation
equals the min-cut decoding test.  Analogue of audit5's literal.py, for U."""
import itertools, random
from r7_auditU_check import delta, min_positions, excursions_from, captype, primitive

def dyck(m):
    if m==0: yield ''
    for k in range(m):
        for u in dyck(k):
            for v in dyck(m-1-k):
                yield 'a'+u+'b'+v
def exc_sem(s): return list(dyck(s-1)) and ['a'+z+'b' for z in dyck(s-1)]
def tau(C,s,maxlen):
    if s<C: return exc_sem(s)
    out=[]
    for t in range(C, maxlen//2+1): out += exc_sem(t)
    return out

def literal(M,C,N):
    out=set()
    for v in M:
        for parts in itertools.product(*[tau(C,s,N) for s in v]):
            w=''.join(parts)
            if len(w)!=N: continue
            for i in range(N): out.add(w[i:]+w[:i])
    return out

def decode(M,C,N):
    Ms=set(M); out=set()
    for bits in itertools.product('ab',repeat=N):
        w=''.join(bits)
        if delta(w)!=0: continue
        for i in min_positions(w):
            if captype(excursions_from(w,i),C) in Ms: out.add(w); break
    return out

random.seed(7); bad=0; ntest=0
for C in (2,3,4):
    alph=list(range(1,C+1))
    allv=[tuple(v) for L in range(1,5) for v in itertools.product(alph,repeat=L)]
    for trial in range(8):
        M=set(random.sample(allv,min(len(allv),random.randint(1,8))))
        for N in range(2,15,2):
            a_,b_=literal(M,C,N),decode(M,C,N); ntest+=1
            if a_!=b_:
                bad+=1; print("MISMATCH",C,N,sorted(M),sorted(a_^b_)[:4])
print("literal-vs-decode: %d comparisons, %d mismatches"%(ntest,bad))

"""Coordinator check of r8_amb: Counterexample X and Prop E. Independent of the agent's script."""
from math import comb
def is_prim(w):
    n=len(w)
    for d in range(1,n):
        if n%d: continue
        if all(w[i]==w[i-d] for i in range(d,n)): return False
    return n>0

# Counterexample X: S->A, A->aabbA | Aba | a.  Claim L(G_X) = {(aabb)^i a (ba)^j}, all primitive, amb = C(i+j,i).
# Generate the language by brute-force derivation (bounded depth) and compare with the closed form.
from functools import lru_cache
def derive(maxsteps):
    # returns dict word -> number of distinct leftmost-ish derivation trees, via explicit tree enumeration
    out={}
    def rec(sent, steps):
        if 'A' not in sent:
            out[sent]=out.get(sent,0)+1; return
        if steps==0: return
        i=sent.index('A')
        for rhs in ('aabbA','Aba','a'):
            rec(sent[:i]+rhs+sent[i+1:], steps-1)
    rec('A', maxsteps)
    return out
words = derive(9)
closed = {}
for i in range(0,9):
    for j in range(0,9):
        if i+j<=8: closed[('aabb'*i)+'a'+('ba'*j)] = comb(i+j,i)
# every generated word must be of the closed form, and primitive
bad_form = [w for w in words if w not in closed]
nonprim  = [w for w in words if not is_prim(w)]
# ambiguity: compare counts for words fully generated within the depth budget
amb_ok = all(words[w] == closed[w] for w in words
             if w in closed and len(w)//2 + 1 <= 6)   # only words safely inside the budget
print(f"[X] words generated = {len(words)}")
print(f"[X] outside the closed form {{(aabb)^i a (ba)^j}} : {len(bad_form)}")
print(f"[X] non-primitive words                          : {len(nonprim)}")
print(f"[X] #a-#b values seen: {sorted({w.count('a')-w.count('b') for w in words})}")
print(f"[X] tree counts match C(i+j,i) where fully enumerated: {amb_ok}")
mx = max((v for w,v in words.items() if w in closed), default=0)
print(f"[X] max trees for one word within budget = {mx}  (exponential growth)")

# Prop E: duplicating a nonterminal doubles trees per use and keeps the language.
# G: A -> aAb | ab.  G': add A0 with copies of A's rules, plus A -> A0.
def trees(w, dup):
    @lru_cache(maxsize=None)
    def f(s, nt):
        # nt: 'A' or 'A0'; count parse trees of s from nt
        tot = 0
        if s == 'ab': tot += 1
        if len(s) >= 4 and s[0]=='a' and s[-1]=='b': tot += f(s[1:-1], 'A')
        if dup and nt=='A': tot += f(s, 'A0')      # A -> A0
        return tot
    return f(w,'A')
for m in range(1,9):
    w = 'a'*m + 'ab' + 'b'*m
    print(f"[E] |w|={len(w):2d}  trees in G = {trees(w,False)}   trees in G' = {trees(w,True)}  (= 2^{m}={2**m})")

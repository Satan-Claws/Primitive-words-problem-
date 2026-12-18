"""Coordinator check of r9_ufk: Prop RUN, Prop D, and the F_i pumping family. Independent code."""
import math

def is_prim(w):
    n=len(w)
    for d in range(1,n):
        if n%d: continue
        if all(w[i]==w[i-d] for i in range(d,n)): return False
    return n>0

def UF(w,k):                      # some cyclic k-factor occurs exactly once
    n=len(w); ww=w+w
    c={}
    for p in range(n):
        f=ww[p:p+k]; c[f]=c.get(f,0)+1
    return any(v==1 for v in c.values())

def k1(n): return math.floor(math.log2(n))+1
def k2(n): return math.ceil(2*math.log2(n))

print("--- Prop RUN witness  0^k 1^k 0^k 1^(n-3k)  : primitive but not in UF_k ---")
bad=0; tested=0
for k in range(2,9):
    for extra in range(1,40):
        n=3*k+extra
        if extra==k: continue                      # that case is (0^k 1^k)^2, non-primitive
        w='0'*k+'1'*k+'0'*k+'1'*extra
        tested+=1
        p=is_prim(w)
        if not p or UF(w,k): bad+=1
print(f"    words tested = {tested}   failures (non-primitive, or still in UF_k) = {bad}")

print("\n--- the same witness at the two k scales used in the campaign ---")
for n in (64,128,256,512,1024,4096):
    for name,k in (("k1",k1(n)),("k2",k2(n))):
        if 3*k+1>n: continue
        w='0'*k+'1'*k+'0'*k+'1'*(n-3*k)
        print(f"    n={n:5d} {name}={k:2d}  primitive={is_prim(w)}  in UF_k={UF(w,k)}")

print("\n--- F_i = 0^i 1 0^(i+1) 1 : primitive, and leaves UF_k as i grows ---")
print("        i    n   k1  inUF(k1)   k2  inUF(k2)  primitive   Bar-Hillel form ok")
for i in (2,3,4,5,6,8,12,20,40,80):
    F='0'*i+'1'+'0'*(i+1)+'1'
    n=len(F)
    bh = ('' + '0'*i + '1' + '0'*i + '01') == F        # (u,v,w,x,y)=(eps,0,1,0,01)
    print(f"      {i:4d} {n:4d}  {k1(n):3d}   {str(UF(F,k1(n))):6}  {k2(n):3d}   {str(UF(F,k2(n))):6}   {str(is_prim(F)):6}      {bh}")

print("\n--- so L_F = {F_i} is an infinite CFL inside Q whose intersection with UF_k is finite ---")
for name,kf in (("k1",k1),("k2",k2)):
    inside=[i for i in range(1,200) if UF('0'*i+'1'+'0'*(i+1)+'1', kf(2*i+3))]
    print(f"    {name}: i<=199 with F_i in UF_k : {inside}   (count {len(inside)})")
    allprim=all(is_prim('0'*i+'1'+'0'*(i+1)+'1') for i in range(1,200))
    print(f"        every F_i primitive for i<=199 : {allprim}")

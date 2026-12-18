from itertools import product
def prim(w):
    n=len(w); return all(n%d or w!=w[:d]*(n//d) for d in range(1,n))
# Prop S: w = 1y0y with y in 1 Sigma* 0; beta = w_{h+1} (first letter of the 2nd y),
# delta = w_{n-1} (last letter). Pumping both to exponent 2 should give (1y0)^2.
bad=tot=0
for L in range(2,15):
    for mid in product("01",repeat=L-2):
        y="1"+"".join(mid)+"0"
        w="1"+y+"0"+y; n=len(w); h=n//2
        # alpha beta gamma delta epsilon  with beta = w[h+1], delta = w[n-1]
        W=w[:h+1]+w[h+1]*2+w[h+2:n-1]+w[n-1]*2
        tot+=1
        if W!=("1"+y+"0")*2 or prim(W): bad+=1
print(f"Prop S: y over lengths 2..14 in 1*0 -> {tot} words, failures {bad}")
y="1010"; w="1"+y+"0"+y; n=len(w); h=n//2
print(f"  example: w = {w} (in T), pumped = {w[:h+1]+w[h+1]*2+w[h+2:n-1]+w[n-1]*2} = ({'1'+y+'0'})^2")
# 'min span = 1': is there always a 2-position change turning some T-word into a power?
print("min span: smallest |i-j| ... distinct positions whose flip/insert reaches a power (span 1 means adjacent-free single pair)")
for n in (8,10,12,14,16):
    k=n//2-1; found=None
    for yb in product("01",repeat=k):
        y="".join(yb); w="1"+y+"0"+y
        if y and y[0]=="1" and y[-1]=="0": found=w; break
    print(f"  n={n:2d}: witness {found} -> pumped is a square: {not prim(found[:n//2+1]+found[n//2+1]*2+found[n//2+2:n-1]+found[n-1]*2)}")

"""Round 9, task `outside`.  Part 3: explicit CF supersets of T and their minimal overshoot.

For FIXED finite S, R subset of {1,2,...}, put
    L(S,R) = { w in Sigma^{2h} : w_0 = 1, w_h = 0,
               w_i = w_{i+h} for every i in S with i < h,
               w_{h-r} = w_{2h-r} for every r in R with r <= h-1 }.
Each constraint pins a CONSTANT-position letter pair, so (finite union over the pinned
letters) L(S,R) is a one-counter CFL; and T is contained in L(S,R) for every S, R.
mu(S,R) = length of the shortest non-primitive word of L(S,R)  ("overshoot").
"""
from itertools import product

def nonprim(n):
    out = set()
    for d in range(1, n):
        if n % d: continue
        for x in product('01', repeat=d):
            out.add(''.join(x) * (n // d))
    return out

def inL(w, S, R):
    n = len(w)
    if n % 2 or n == 0: return False
    h = n // 2
    if w[0] != '1' or w[h] != '0': return False
    for i in S:
        if i < h and w[i] != w[i+h]: return False
    for r in R:
        if 1 <= r <= h-1 and w[h-r] != w[2*h-r]: return False
    return True

def mu(S, R, maxn=40):
    for n in range(2, maxn+1, 2):
        for w in sorted(nonprim(n)):
            if inL(w, S, R):
                return n, w
    return None, None

print("mu(L_j) with S={1..j}, R=empty   (prefix matching only)")
for j in range(0, 10):
    n, w = mu(set(range(1, j+1)), set(), 36)
    print(f"  j={j:2d}  mu={n}   witness {w}")

print()
print("mu with S={1..j}, R={1..j}   (prefix+suffix matching)")
for j in range(0, 7):
    n, w = mu(set(range(1, j+1)), set(range(1, j+1)), 36)
    print(f"  j={j:2d}  mu={n}   witness {w}")

print()
print("mu with S={1..j} union R={1..k}, mixed table (rows j, cols k)")
for j in range(0, 6):
    row = []
    for k in range(0, 6):
        n, w = mu(set(range(1, j+1)), set(range(1, k+1)), 32)
        row.append(str(n))
    print(f"  j={j}: " + " ".join(f"{x:>4}" for x in row))

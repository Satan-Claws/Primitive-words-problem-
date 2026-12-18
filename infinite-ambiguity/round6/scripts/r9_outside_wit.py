"""Round 9, task `outside`.  Exactness half of Theorem OV: at length 6(j+1) the non-primitive
words of L_j are exactly the 2^j cubes x^3 with x in T of length 2j+2."""
from itertools import product
def inL(w, j):
    n = len(w); h = n // 2
    if w[0] != '1' or w[h] != '0': return False
    return all(i >= h or w[i] == w[i+h] for i in range(1, j+1))
for j in range(0, 6):
    n = 6*(j+1); found = set()
    for d in range(1, n):
        if n % d: continue
        for x in product('01', repeat=d):
            w = ''.join(x) * (n // d)
            if inL(w, j): found.add(w)
    pred = {('1' + a + '0' + a) * 3 for a in map(''.join, product('01', repeat=j))}
    print(f"j={j}  n={n}  found={len(found)}  predicted={len(pred)}  equal={found == pred}")

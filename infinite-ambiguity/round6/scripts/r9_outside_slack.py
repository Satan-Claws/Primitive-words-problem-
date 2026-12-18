"""Round 9, task `outside`.  Part 1: the FORCED SLACK of a CF superset of T.

T = {1 y 0 y}.  For w in T of length n and a Bar-Hillel window bound p, enumerate every
decomposition w = a b g d e with |b g d| <= p and |b d| >= 1, and ask whether the pumped
images stay inside T.  A word w is `grammar-safe at p` if SOME such decomposition has
both  a g e  (i=0)  and  a b b g d d e  (i=2)  inside T; otherwise EVERY pumping
decomposition of w that a grammar could use produces a word of L(G) \\ T, i.e. forced slack.
"""
import sys
from itertools import product

def inT(w):
    n = len(w)
    if n % 2 or n == 0: return False
    h = n // 2
    return w[0] == '1' and w[h] == '0' and w[1:h] == w[h+1:]

def Twords(n):
    h = n // 2
    for y in product('01', repeat=h-1):
        y = ''.join(y)
        yield '1' + y + '0' + y

def scan(n, p):
    safe = []
    tot = 0
    escapes = {}            # w -> list of (i,b,g,e) decompositions that stay in T
    for w in Twords(n):
        tot += 1
        good = []
        for i in range(0, n+1):
            for b in range(0, p+1):
                for g in range(0, p+1-b):
                    for e in range(0, p+1-b-g):
                        if b + e == 0: continue
                        if i + b + g + e > n: continue
                        A = w[:i]; B = w[i:i+b]; G = w[i+b:i+b+g]
                        D = w[i+b+g:i+b+g+e]; E = w[i+b+g+e:]
                        if inT(A+G+E) and inT(A+B+B+G+D+D+E):
                            good.append((i,b,g,e))
        if good:
            safe.append(w); escapes[w] = good
    return tot, safe, escapes

for n in range(8, 23, 2):
    for p in (4, 6, 8):
        tot, safe, esc = scan(n, p)
        print(f"n={n:3d} p={p}  |T|={tot:6d}  grammar-safe={len(safe):6d}"
              f"  forced-slack words={tot-len(safe):6d}")
        if safe and p == 8 and n <= 16:
            print("      safe w:", ", ".join(safe[:6]), "..." if len(safe) > 6 else "")
    sys.stdout.flush()

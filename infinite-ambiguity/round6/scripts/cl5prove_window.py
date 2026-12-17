"""cl5prove: exhaustive checks for Theorem W (window rigidity) and Prop D (repair distance).

T = {1y0y : y in {0,1}*}.  n even, m = n/2.  All indices 0-based.

Part 1 (Theorem W).  For every even n <= NMAX, every non-primitive P in {0,1}^n and every
interval I = [i,k), test whether P is a "single-window transplant" of two T-words, i.e.
  exists w1,w2 in T with P = w1 outside I and P = w2 inside I.
That holds iff
  (a) every antipodal pair {j,j+m} wholly outside I, j != 0, has P_j = P_{j+m}, and the
      same for pairs wholly inside I;
  (b) P_0 = 1 whenever 0 is in / out of I accordingly, and P_m = 0 likewise  (both always).
For every such (P,I) the script checks the predicted alignment: there is an exponent q of P,
odd, q >= 3, q | n, n/q even, with e = n/(2q), such that
  B = { r in [0,2q) : r*e in I }  contains exactly one of {r, r+q} for every r = 1..q-1.
It also records lambda - q where lambda = |B| (predicted to be in {-1,0,1}).

Part 2 (Prop D).  min Hamming distance from T to the non-primitive words of
ODD = {|w|_0, |w|_1 both odd}, and the witnesses at distance 2.

Runtime: a few seconds for NMAX = 28 (Part 1) and 32 (Part 2).
"""

def nonprimitive_words(n):
    out = set()
    for d in range(1, n):
        if n % d: continue
        q = n // d
        for v in range(1 << d):
            bits = tuple((v >> i) & 1 for i in range(d))
            out.add(bits * q)
    return out

def exponents(P):
    n = len(P)
    return [n // d for d in range(1, n) if n % d == 0 and all(P[i] == P[i % d] for i in range(n))]

def transplants(n):
    """all (P, i, k) with P non-primitive and P a single-window transplant of two T-words"""
    m = n // 2
    recs = []
    for P in nonprimitive_words(n):
        for i in range(n + 1):
            for k in range(i, n + 1):
                inI = [i <= t < k for t in range(n)]
                ok = True
                for j in range(1, m):
                    if inI[j] == inI[j + m] and P[j] != P[j + m]:
                        ok = False; break
                if ok and (P[0] != 1 or P[m] != 0):
                    ok = False
                if ok:
                    recs.append((P, i, k, tuple(exponents(P))))
    return recs

def part1(nmax=28):
    print("Part 1: Theorem W (single-window transplants between T-words)")
    for n in range(6, nmax + 1, 2):
        m = n // 2
        recs = transplants(n)
        if not recs:
            print("n=%2d  no non-primitive single-window transplant exists" % n); continue
        bad, Ds, lam, qs = [], set(), set(), set()
        for P, i, k, E in recs:
            Ds.add(k - i); good = False
            for q in E:
                if q % 2 == 0 or q < 3 or n % q or (n // q) % 2: continue
                e = n // (2 * q)
                B = set(r for r in range(2 * q) if i <= r * e < k)
                if all(len(B & {r, r + q}) == 1 for r in range(1, q)):
                    good = True; qs.add(q); lam.add(len(B) - q); break
            if not good: bad.append((P, i, k, E))
        print("n=%2d  #(P,I)=%5d  |I| in [%d,%d] (m=%d, max|D-m|=%d)  q used %s  lambda-q %s  violations=%d"
              % (n, len(recs), min(Ds), max(Ds), m, max(abs(d - m) for d in Ds),
                 sorted(qs), sorted(lam), len(bad)))
        if bad: print("   VIOLATION:", bad[0])

def dist_to_T(P):
    n = len(P); m = n // 2
    return (sum(1 for j in range(1, m) if P[j] != P[j + m])
            + (P[0] != 1) + (P[m] != 0))

def is_cube_1a0a(P):
    n = len(P)
    if n % 6: return False
    d = n // 3; e = d // 2; v = P[:d]
    return (list(P) == list(v) * 3 and v[0] == 1 and v[e] == 0
            and all(v[t] == v[t + e] for t in range(1, e)))

def part2(nmax=32):
    print("\nPart 2: Prop D (Hamming distance from T to non-primitive words of ODD)")
    for n in range(6, nmax + 1, 2):
        best, wit = None, []
        for P in nonprimitive_words(n):
            if sum(P) % 2 == 0 or (n - sum(P)) % 2 == 0: continue
            d = dist_to_T(P)
            if best is None or d < best: best, wit = d, [P]
            elif d == best: wit.append(P)
        qs = [q for q in range(3, n + 1, 2) if n % q == 0 and (n // q) % 2 == 0]
        pred = min(qs) - 1 if qs else None
        print("n=%2d  min dist = %-4s  predicted q_min-1 = %-4s  #witnesses = %-3d  all of form (1a0a)^3: %s"
              % (n, best, pred, len(wit), all(map(is_cube_1a0a, wit)) if wit else "-"))

if __name__ == "__main__":
    part1(); part2()

"""r9_ulp_core.py -- ULP (unique longest canonical piece): soundness, coverage, ties.

Self-contained; shares no code with r8_density_pieces.py / r8_tower_*.py / r9_bignocf_core.py.
Run:  python3 -I r9_ulp_core.py <cmd> [args]

Canonical cut rule (shift-invariant form, see brief warning (i)):
  Delta > 0 : t is a cut iff S_s > S_t for every s in (t, t+n]   (bi-infinite walk, S_{t+n}=S_t+Delta)
  Delta = 0 : t is a cut iff S_t is the cyclic minimum
  Delta < 0 : cuts of swap(w)
Pieces = the cyclic factors between consecutive cuts.

Commands:
  sound N          every proper power of length <= N: check rejected by ULP, PRIMLEN, UMIN, GCD1
  miss N           per length n <= N: #primitive necklaces, # missed by ULP / PRIMLEN / ULP^+ ...
  wit N            smallest witnesses, with their piece factorisations
  ties N T         Monte Carlo of the ET-relevant tie events at length N, T trials
  slice4 N         exponent set of ULP inside a*b*a*b*, exponents <= N: print the complement
  slice6 N         same inside a*b*a*b*a*b*
"""
import sys
from itertools import product

# ---------------------------------------------------------------- decomposition

def swap(w):
    return bytes(1 - c for c in w)

def cuts(w):
    """Cut positions (sorted) of the canonical decomposition. w: bytes of 0/1, 1 = a = +1."""
    n = len(w)
    S = [0] * (n + 1)
    for i, c in enumerate(w):
        S[i + 1] = S[i] + (1 if c else -1)
    D = S[n]
    if D < 0:
        return cuts(swap(w))
    if D == 0:
        m = min(S[:n])
        return [t for t in range(n) if S[t] == m]
    out = []
    for t in range(n):
        ok = True
        for s in range(t + 1, t + n + 1):
            q, r = divmod(s, n)
            if S[r] + D * q <= S[t]:
                ok = False
                break
        if ok:
            out.append(t)
    return out

def piece_lengths(w):
    c = cuts(w)
    n = len(w)
    k = len(c)
    return [(c[(i + 1) % k] - c[i]) % n if k > 1 else n for i in range(k)]

def pieces(w):
    c = cuts(w)
    n = len(w)
    k = len(c)
    ww = w + w
    return [ww[c[i]: c[i] + (((c[(i + 1) % k] - c[i]) % n) if k > 1 else n)] for i in range(k)]

# ---------------------------------------------------------------- certificates

def ULP(w):
    L = piece_lengths(w)
    m = max(L)
    return L.count(m) == 1

def UMIN(w):
    L = piece_lengths(w)
    m = min(L)
    return L.count(m) == 1

def GCD1(w):
    from math import gcd
    L = piece_lengths(w)
    mult = {}
    for x in L:
        mult[x] = mult.get(x, 0) + 1
    g = 0
    for v in mult.values():
        g = gcd(g, v)
    return g == 1

def is_prim_seq(seq):
    """seq: tuple; primitive as a word (not a proper power)."""
    r = len(seq)
    for d in range(1, r):
        if r % d == 0 and all(seq[i] == seq[i % d] for i in range(r)):
            return False
    return True

def PRIMLEN(w):
    """maximal sound certificate that reads only the cyclic sequence of piece LENGTHS."""
    return is_prim_seq(tuple(piece_lengths(w)))

def BIG(w):
    L = piece_lengths(w)
    return max(L) * 2 > sum(L)

CERTS = [("ULP", ULP), ("BIG", BIG), ("UMIN", UMIN), ("GCD1", GCD1), ("PRIMLEN", PRIMLEN)]

def is_primitive(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True

# ---------------------------------------------------------------- Lyndon words

def lyndon_words(n):
    """Duval: all Lyndon words of length exactly n over {0,1}; one per primitive necklace."""
    w = [-1]
    while w:
        w[-1] += 1
        m = len(w)
        if m == n:
            yield bytes(w)
        while len(w) < n:
            w.append(w[-m])
        while w and w[-1] == 1:
            w.pop()

# ---------------------------------------------------------------- commands

def cmd_sound(N):
    bad = 0
    tot = 0
    for n in range(2, N + 1):
        for d in range(1, n):
            if n % d:
                continue
            p = n // d
            for v in range(1 << d):
                x = bytes((v >> i) & 1 for i in range(d))
                if not is_primitive(x):
                    continue
                w = x * p
                tot += 1
                for nm, f in CERTS:
                    if f(w):
                        print("UNSOUND", nm, "".join("ba"[c] for c in w))
                        bad += 1
    print("proper powers tested (primitive root, length<=%d): %d ; unsound acceptances: %d" % (N, tot, bad))

def cmd_miss(N):
    print("  n   prim.necklaces   ULP-miss   PRIMLEN-miss  ULPuUMIN-miss  ULPuUMINuGCD1  share(ULP)")
    for n in range(1, N + 1):
        tot = mu = mp = mb = mg = 0
        for w in lyndon_words(n):
            tot += 1
            u = ULP(w)
            if not u:
                mu += 1
            if not PRIMLEN(w):
                mp += 1
            if not (u or UMIN(w)):
                mb += 1
            if not (u or UMIN(w) or GCD1(w)):
                mg += 1
        print("%3d %14d %10d %12d %14d %14d  %.5f" %
              (n, tot, mu, mp, mb, mg, mu / tot if tot else 0.0))

def cmd_wit(N):
    for n in range(1, N + 1):
        found = []
        for w in lyndon_words(n):
            if not ULP(w):
                found.append(w)
                if len(found) >= 3:
                    break
        if found:
            print("n=%d" % n)
            for w in found:
                ps = pieces(w)
                print("   %s   pieces: %s   lengths %s  prim=%s  PRIMLEN=%s" % (
                    "".join("ba"[c] for c in w),
                    " | ".join("".join("ba"[c] for c in p) for p in ps),
                    piece_lengths(w), is_primitive(w), PRIMLEN(w)))
            return

def cmd_ties(N, T):
    import random
    rnd = random.Random(20261218)
    cnt = {g: 0 for g in (0, 1, 2, 4, 8)}
    uniq = 0
    second_tied = 0
    nb = 0
    for _ in range(T):
        w = bytes(rnd.getrandbits(1) for _ in range(N))
        L = sorted(piece_lengths(w), reverse=True)
        if len(L) >= 2 and L[0] > L[1]:
            uniq += 1
        if len(L) >= 3 and L[0] > L[1] and L[1] == L[2]:
            second_tied += 1
        for g in cnt:
            # ET hypothesis: >= 2 other pieces within g of the champion
            if len(L) >= 3 and L[2] >= L[0] - g:
                cnt[g] += 1
        nb += (sum(1 for x in L if x == L[0]) == 1)
    print("n=%d trials=%d" % (N, T))
    print("  P(unique longest piece)          = %.4f" % (nb / T))
    print("  P(2nd level tied | ULP)          = %.4f" % (second_tied / max(uniq, 1)))
    for g in sorted(cnt):
        print("  P(>=2 other pieces within g=%d)  = %.4f" % (g, cnt[g] / T))

def _word(exps, letters):
    out = []
    for e, c in zip(exps, letters):
        out.extend([c] * e)
    return bytes(out)

def cmd_slice(N, blocks):
    letters = [1 if i % 2 == 0 else 0 for i in range(blocks)]  # a b a b ...
    comp = []
    tot = 0
    for exps in product(range(N + 1), repeat=blocks):
        if sum(exps) == 0:
            continue
        w = _word(exps, letters)
        tot += 1
        if not ULP(w):
            comp.append(exps)
    print("blocks=%d exponents<=%d : %d words, %d NOT in ULP" % (blocks, N, tot, len(comp)))
    for e in comp[:400]:
        print("   ", e, "  n=%d" % sum(e), " lengths", piece_lengths(_word(e, letters)),
              " prim=", is_primitive(_word(e, letters)))
    if len(comp) > 400:
        print("    ... (%d more)" % (len(comp) - 400))

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "sound":
        cmd_sound(int(sys.argv[2]))
    elif c == "miss":
        cmd_miss(int(sys.argv[2]))
    elif c == "wit":
        cmd_wit(int(sys.argv[2]))
    elif c == "ties":
        cmd_ties(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "slice4":
        cmd_slice(int(sys.argv[2]), 4)
    elif c == "slice6":
        cmd_slice(int(sys.argv[2]), 6)
    else:
        print(__doc__)

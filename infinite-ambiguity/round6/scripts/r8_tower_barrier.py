#!/usr/bin/env python3
"""r8_tower: the type-collision barrier for the operators T (walk.md) and U (balanced.md).

Independent re-implementation (shares no code with balanced_exc.py / balanced_cov2.c).
a = 0 (+1), b = 1 (-1).

Commands:
  canon N          canonicity of the T and U decompositions (every rotation that lies in
                   P^+ / Exc^+ yields a cyclic rotation of the same piece sequence), n <= N
  pieces S         list P_s (first-passage pieces of length 2s-1) and Exc_s, check Catalan
  collide          the explicit smallest collision witnesses for T and for U
  table N          per-length table: primitive necklaces, and how many are level-1
                   unreachable under exact-size typing (hence under every size cap C)
  bal N            same, restricted to the balanced slice, per cap C
  tower N L0       recursive coverage of the pure T/U tower (binary type, base = primitive
                   words of length <= L0)
"""
import sys
from itertools import product

A, B = 0, 1


def delta(w):
    return sum(1 if c == A else -1 for c in w)


def is_prim(w):
    n = len(w)
    for d in range(1, n):
        if n % d:
            continue
        if all(w[i] == w[i % d] for i in range(n)):
            return False
    return True


def rots(w):
    n = len(w)
    return [tuple(w[(i + r) % n] for i in range(n)) for r in range(n)]


def neck(w):
    return min(rots(w))


# ---------- the two piece sets ----------
def gen_pieces(smax):
    """P_s = {z a : z in B, |z| = 2s-2}, B = Delta 0, all prefix sums <= 0."""
    out = {}
    for s in range(1, smax + 1):
        L = 2 * s - 2
        acc = []
        for z in product((A, B), repeat=L):
            S = 0
            ok = True
            for c in z:
                S += 1 if c == A else -1
                if S > 0:
                    ok = False
                    break
            if ok and S == 0:
                acc.append(tuple(z) + (A,))
        out[s] = acc
    return out


def gen_exc(smax):
    """Exc_s = {a z b : z Dyck of length 2s-2}."""
    out = {}
    for s in range(1, smax + 1):
        L = 2 * s - 2
        acc = []
        for z in product((A, B), repeat=L):
            S = 0
            ok = True
            for c in z:
                S += 1 if c == A else -1
                if S < 0:
                    ok = False
                    break
            if ok and S == 0:
                acc.append((A,) + tuple(z) + (B,))
        out[s] = acc
    return out


def catalan(k):
    from math import comb
    return comb(2 * k, k) // (k + 1)


# ---------- decompositions ----------
def fp_split(w):
    """w a word with Delta>0 that 'ends at a strict maximum'; return its piece list,
    or None if it does not end at a strict maximum."""
    D = delta(w)
    if D <= 0:
        return None
    S = 0
    for t, c in enumerate(w):
        S += 1 if c == A else -1
        if t < len(w) - 1 and S >= D:
            return None
    out, cur, lev = [], [], 0
    for c in w:
        cur.append(c)
        lev += 1 if c == A else -1
        if lev == 1:
            out.append(tuple(cur))
            cur = []
            lev = 0
    return out if not cur else None


def fp_pieces_cyc(w):
    """canonical first-passage pieces of the cyclic word w (Delta != 0; swap if < 0)."""
    D = delta(w)
    assert D != 0
    v = tuple(c ^ 1 for c in w) if D < 0 else tuple(w)
    for r in rots(v):
        p = fp_split(r)
        if p is not None:
            return p
    raise AssertionError("no valid rotation")


def exc_split(w):
    """w balanced with all prefix sums >= 0: its excursion list; else None."""
    S = 0
    for c in w:
        S += 1 if c == A else -1
        if S < 0:
            return None
    if S != 0:
        return None
    out, cur, lev = [], [], 0
    for c in w:
        cur.append(c)
        lev += 1 if c == A else -1
        if lev == 0:
            out.append(tuple(cur))
            cur = []
    return out if not cur else None


def exc_cyc(w):
    for r in rots(w):
        e = exc_split(r)
        if e is not None:
            return e
    raise AssertionError("no valid rotation")


def pieces_cyc(w):
    """the canonical piece sequence of a cyclic word under the applicable operator."""
    return exc_cyc(w) if delta(w) == 0 else fp_pieces_cyc(w)


def size_of(p, bal):
    return len(p) // 2 if bal else (len(p) + 1) // 2


def typeword(w, C=None):
    """exact-size type word (C=None) or size capped at C."""
    bal = (delta(w) == 0)
    ps = pieces_cyc(w)
    s = [size_of(p, bal) for p in ps]
    if C is not None:
        s = [min(x, C) for x in s]
    return tuple(s)


def cyc_prim(v):
    """primitivity of v as a word (cyclic rotations of a p-th power are p-th powers)."""
    n = len(v)
    for d in range(1, n):
        if n % d:
            continue
        if all(v[i] == v[i % d] for i in range(n)):
            return False
    return True


# ---------- commands ----------
def cmd_canon(N):
    """Every rotation of w lying in P^+ gives a cyclic rotation of the same piece
    sequence (same for Exc^+). This is what makes 'the type word of w' well defined,
    and hence what makes the barrier argument airtight."""
    badT = badU = 0
    nT = nU = 0
    for n in range(2, N + 1):
        for w in product((A, B), repeat=n):
            D = delta(w)
            if D > 0:
                seqs = []
                for r in rots(w):
                    p = fp_split(r)
                    if p is not None:
                        seqs.append(tuple(p))
                if not seqs:
                    badT += 1
                    continue
                nT += 1
                base = seqs[0]
                k = len(base)
                allr = {tuple(base[(i + j) % k] for i in range(k)) for j in range(k)}
                if any(s not in allr for s in seqs):
                    badT += 1
                    if badT < 4:
                        print("  T-noncanonical:", w, seqs)
            if D == 0 and n > 0:
                seqs = []
                for r in rots(w):
                    e = exc_split(r)
                    if e is not None:
                        seqs.append(tuple(e))
                if not seqs:
                    badU += 1
                    continue
                nU += 1
                base = seqs[0]
                k = len(base)
                allr = {tuple(base[(i + j) % k] for i in range(k)) for j in range(k)}
                if any(s not in allr for s in seqs):
                    badU += 1
                    if badU < 4:
                        print("  U-noncanonical:", w, seqs)
    print(f"canonicity n<={N}: T checked {nT} words, {badT} bad; U checked {nU} words, {badU} bad")


def cmd_pieces(S):
    P = gen_pieces(S)
    E = gen_exc(S)
    for s in range(1, S + 1):
        print(f"s={s}: |P_s|={len(P[s])} (len {2*s-1})  |Exc_s|={len(E[s])} (len {2*s}) "
              f" Catalan({s-1})={catalan(s-1)}")
        assert len(P[s]) == catalan(s - 1) and len(E[s]) == catalan(s - 1)


def show(w):
    return "".join("ab"[c] for c in w)


def cmd_collide():
    P = gen_pieces(6)
    E = gen_exc(6)
    print("--- smallest T-collision (two distinct first-passage pieces of equal length) ---")
    for s in range(1, 7):
        if len(P[s]) >= 2:
            f, g = P[s][0], P[s][1]
            w = f + g
            print(f"  s={s}: f={show(f)} g={show(g)}  w=f.g={show(w)} n={len(w)}")
            print(f"    Delta={delta(w)} primitive={is_prim(w)} "
                  f"exact-size typeword={typeword(w)} primitive_type={cyc_prim(typeword(w))}")
            print(f"    pieces recovered: {[show(p) for p in pieces_cyc(w)]}")
            # three-piece odd-length witness
            w3 = f + f + g
            print(f"    odd witness w=f.f.g={show(w3)} n={len(w3)} primitive={is_prim(w3)} "
                  f"type={typeword(w3)} primitive_type={cyc_prim(typeword(w3))}")
            break
    print("--- smallest U-collision (two distinct excursions of equal length) ---")
    for s in range(1, 7):
        if len(E[s]) >= 2:
            e1, e2 = E[s][0], E[s][1]
            w = e1 + e2
            print(f"  s={s}: E1={show(e1)} E2={show(e2)}  w={show(w)} n={len(w)}")
            print(f"    Delta={delta(w)} primitive={is_prim(w)} "
                  f"exact-size typeword={typeword(w)} primitive_type={cyc_prim(typeword(w))}")
            print(f"    excursions recovered: {[show(p) for p in pieces_cyc(w)]}")
            break
    # families at every even length
    print("--- infinite families ---")
    for s in range(3, 7):
        if len(E[s]) >= 2:
            e1, e2 = E[s][0], E[s][1]
            w = e1 + e2
            assert is_prim(w) and not cyc_prim(typeword(w))
            print(f"  U family n={4*s}: {show(w)}  OK")
    for s in range(3, 7):
        if len(P[s]) >= 2:
            f, g = P[s][0], P[s][1]
            w = f + g
            assert is_prim(w) and not cyc_prim(typeword(w))
            print(f"  T family n={4*s-2}: {show(w)}  OK")


def necklaces(n):
    seen = set()
    for w in product((A, B), repeat=n):
        c = neck(w)
        if c in seen:
            continue
        seen.add(c)
        yield c


def cmd_table(N):
    print(" n | prim.necklaces | level-1 unreachable (exact-size type imprimitive) | share")
    for n in range(2, N + 1):
        tot = 0
        bad = 0
        for w in necklaces(n):
            if not is_prim(w):
                continue
            tot += 1
            if n == 1:
                continue
            tw = typeword(w)
            if len(tw) >= 2 and not cyc_prim(tw):
                bad += 1
        print(f"{n:3d} | {tot:14d} | {bad:48d} | {bad/max(tot,1):.4f}")


def cmd_bal(N):
    caps = [2, 3, 4, 6, 8, None]
    hdr = "  n | bal.prim.neck | " + " | ".join(f"C={c if c else 'inf'}" for c in caps)
    print(hdr)
    for n in range(2, N + 1, 2):
        tot = 0
        bad = {c: 0 for c in caps}
        for w in necklaces(n):
            if delta(w) != 0 or not is_prim(w):
                continue
            tot += 1
            for c in caps:
                tw = typeword(w, c)
                if len(tw) >= 2 and not cyc_prim(tw):
                    bad[c] += 1
        print(f"{n:3d} | {tot:13d} | " + " | ".join(f"{bad[c]:6d}" for c in caps))


def cmd_tower(N, L0):
    """pure T/U tower, binary type (size 1 vs >=2), base = primitive words of len <= L0."""
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def cert(w):
        n = len(w)
        if n == 0:
            return False
        if n <= L0:
            return is_prim(w)
        bal = (delta(w) == 0)
        ps = pieces_cyc(w)
        v = tuple(0 if size_of(p, bal) == 1 else 1 for p in ps)
        if len(v) >= n or len(v) == 0:
            return False
        if not cyc_prim(v) and len(v) > 1:
            return False
        return cert(neck(v))

    print(f" n | prim.necklaces | tower-covered | missed | density")
    for n in range(2, N + 1):
        tot = cov = 0
        for w in necklaces(n):
            if not is_prim(w):
                continue
            tot += 1
            if cert(w):
                cov += 1
        print(f"{n:3d} | {tot:14d} | {cov:13d} | {tot-cov:6d} | {cov/max(tot,1):.4f}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "canon":
        cmd_canon(int(sys.argv[2]))
    elif cmd == "pieces":
        cmd_pieces(int(sys.argv[2]))
    elif cmd == "collide":
        cmd_collide()
    elif cmd == "table":
        cmd_table(int(sys.argv[2]))
    elif cmd == "bal":
        cmd_bal(int(sys.argv[2]))
    elif cmd == "tower":
        cmd_tower(int(sys.argv[2]), int(sys.argv[3]))

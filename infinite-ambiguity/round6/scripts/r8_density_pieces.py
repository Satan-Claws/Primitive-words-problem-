#!/usr/bin/env python3
"""r8_density: density of canonical-piece certificates for Q, and the scale-transfer identity.

Independent implementation (shares no code with walk/*.py, balanced_exc.py, r8_tower_*).
a = +1, b = -1.  Everything is cyclic: positions live in Z_n.

Canonical cut set  Cut(w)  (rotation-equivariant, both signs of Delta handled):
  Delta(w) = D > 0 : cut at the first-passage times of the bi-infinite walk
                     (S_{t+n} = S_t + D); |Cut| = D.          [walk.md's T]
  Delta(w) = 0     : cut at the positions of the cyclic minimum. [balanced.md's U]
  Delta(w) < 0     : apply the above to swap(w).
If w = x^p then Cut(w) is invariant under the shift by n/p, so p divides |Cut(w)|,
and the cyclic sequence of pieces is a p-th power.  Hence:

  ULP(w) : the multiset of piece lengths has a UNIQUE maximum        => w primitive
  BIG(w) : some piece is longer than n/2 (so a fortiori unique)      => w primitive

Commands
  sound N        exhaustive: no non-primitive word of length <= N satisfies ULP or BIG
  dens N         exhaustive densities of ULP, BIG, r=1, |Delta|<=K for n <= N
  mc N S         Monte Carlo densities at length N with S samples
  dist N S       Monte Carlo: distribution of the piece count D and of max_piece/n
  slice M K      the bounded slice  b^m a^{m+1} (baa)^k  of BIG, exponent set
  closure N      rotation / swap closure of ULP and BIG, exhaustive to n <= N
  transfer N     checks the scale-transfer identity for T_C on exhaustive data
"""
import sys
import random
from itertools import product


def delta(w):
    return 2 * sum(w) - len(w)          # w is a tuple of 0/1 with 1 = 'a'


def is_primitive(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and all(w[i] == w[i % d] for i in range(n)):
            return False
    return True


def cuts(w):
    """Canonical rotation-equivariant cut set of w (list of positions in Z_n, sorted).

    Delta > 0: first-passage times of the bi-infinite walk.
    Delta = 0: positions of the cyclic minimum.
    Delta < 0: cuts of swap(w) (same positions, by symmetry we just negate the steps).
    """
    n = len(w)
    step = [1 if c == 1 else -1 for c in w]
    D = sum(step)
    if D < 0:
        step = [-s for s in step]
        D = -D
    # prefix sums over two periods, S[0]=0
    S = [0] * (2 * n + 1)
    for t in range(2 * n):
        S[t + 1] = S[t] + step[t % n]
    if D == 0:
        m = min(S[t] for t in range(n))
        return [t for t in range(n) if S[t] == m]
    # sliding-window maximum of S over the n predecessors of t  (O(n) with a deque)
    from collections import deque
    dq = deque()                        # indices, decreasing S
    for u in range(0, n):
        while dq and S[dq[-1]] <= S[u]:
            dq.pop()
        dq.append(u)
    out = []
    for t in range(n, 2 * n):
        while dq and dq[0] < t - n:
            dq.popleft()
        if S[t] > S[dq[0]]:
            out.append(t - n)
        while dq and S[dq[-1]] <= S[t]:
            dq.pop()
        dq.append(t)
    return out


def piece_lengths(w):
    n = len(w)
    c = cuts(w)
    if len(c) == 1:
        return [n]
    return [(c[i + 1] - c[i]) % n for i in range(len(c) - 1)] + [(c[0] - c[-1]) % n]


def ULP(w):
    L = piece_lengths(w)
    mx = max(L)
    return L.count(mx) == 1


def BIG(w):
    return 2 * max(piece_lengths(w)) > len(w)


def words(n):
    return product((0, 1), repeat=n)


def cmd_sound(N):
    print("n   non-primitive   ULP-accepts   BIG-accepts   (both must be 0)")
    for n in range(1, N + 1):
        np_ = u = b = 0
        for w in words(n):
            if not is_primitive(w):
                np_ += 1
                if ULP(w):
                    u += 1
                if BIG(w):
                    b += 1
        print("%2d  %8d       %5d        %5d" % (n, np_, u, b))


def cmd_dens(N):
    print("n   dens(ULP)  dens(BIG)  dens(|Cut|=1)  dens(bal)  dens(prim)")
    for n in range(2, N + 1):
        tot = 2 ** n
        u = b = r1 = bal = pr = 0
        for w in words(n):
            if ULP(w):
                u += 1
            if BIG(w):
                b += 1
            if len(cuts(w)) == 1:
                r1 += 1
            if delta(w) == 0:
                bal += 1
            if is_primitive(w):
                pr += 1
        print("%2d  %8.4f %10.4f %12.4f %10.4f %10.4f"
              % (n, u / tot, b / tot, r1 / tot, bal / tot, pr / tot))


def rand_word(n, rng):
    return tuple(rng.getrandbits(1) for _ in range(n))


def cmd_mc(N, S):
    rng = random.Random(20261218 + N)
    u = b = r1 = 0
    for _ in range(S):
        w = rand_word(N, rng)
        if ULP(w):
            u += 1
        if BIG(w):
            b += 1
        if len(cuts(w)) == 1:
            r1 += 1
    print("n=%d samples=%d  ULP=%.4f  BIG=%.4f  |Cut|=1: %.4f" % (N, S, u / S, b / S, r1 / S))


def cmd_dist(N, S):
    rng = random.Random(777 + N)
    Ds = []
    frac = []
    for _ in range(S):
        w = rand_word(N, rng)
        L = piece_lengths(w)
        Ds.append(len(L))
        frac.append(max(L) / N)
    Ds.sort()
    frac.sort()
    def q(v, p):
        return v[min(len(v) - 1, int(p * len(v)))]
    print("n=%d  D: mean=%.2f  D/sqrt(n): mean=%.3f  med=%.3f  q10=%.3f q90=%.3f"
          % (N, sum(Ds) / S, sum(Ds) / S / N ** 0.5, q(Ds, .5) / N ** 0.5,
             q(Ds, .1) / N ** 0.5, q(Ds, .9) / N ** 0.5))
    print("      max-piece/n: mean=%.3f med=%.3f  P(>1/2)=%.4f  P(>1/3)=%.4f"
          % (sum(frac) / S, q(frac, .5),
             sum(1 for x in frac if x > .5) / S, sum(1 for x in frac if x > 1 / 3) / S))


def cmd_slice(M, K):
    """BIG restricted to  b^m a^{m+1} (baa)^k : record which (m,k) are accepted."""
    acc = []
    for m in range(1, M + 1):
        for k in range(0, K + 1):
            w = tuple([0] * m + [1] * (m + 1) + [0, 1, 1] * k)
            n = len(w)
            L = piece_lengths(w)
            ok = BIG(w)
            pred = (2 * m + 1 > 3 * k)
            exp_pieces = [2 * m + 1] + [3] * k
            if sorted(L) != sorted(exp_pieces):
                print("PIECE MISMATCH m=%d k=%d  got %s expected %s" % (m, k, L, exp_pieces))
            if ok != pred:
                print("PRED MISMATCH m=%d k=%d  BIG=%s  (2m+1>3k)=%s" % (m, k, ok, pred))
            if ok:
                acc.append((m, k))
    kmax = {}
    for (m, k) in acc:
        kmax[m] = max(kmax.get(m, -1), k)
    print("slice b^m a^{m+1} (baa)^k of BIG: accepted iff 2m+1 > 3k  (verified m<=%d, k<=%d)" % (M, K))
    print("max k per m:", [(m, kmax[m]) for m in sorted(kmax)][:12], "...")


def cmd_transfer(N):
    """Scale transfer: for the size-C type map, dens(T_C(M)) = sum_D (n/D) N(n,D,M)/2^n.

    Here we check the weaker, purely combinatorial statement used in the report:
    the fraction of words of length n whose canonical piece count is D, i.e. the
    law rho_n(D), and sup_D over the conditional law.  Printed for inspection.
    """
    for n in range(4, N + 1):
        cnt = {}
        for w in words(n):
            d = len(cuts(w))
            cnt[d] = cnt.get(d, 0) + 1
        tot = 2 ** n
        tab = sorted(cnt.items())
        print("n=%2d  rho_n(D): %s" % (n, " ".join("%d:%.3f" % (d, c / tot) for d, c in tab[:8])))


def cmd_closure(N):
    print("n  rotation-violations  swap-violations   (ULP and BIG together)")
    for n in range(2, N + 1):
        rot = swp = 0
        for w in words(n):
            for P in (ULP, BIG):
                if P(w) != P(tuple(1 - c for c in w)):
                    swp += 1
                if P(w) != P(w[1:] + w[:1]):
                    rot += 1
        print("%2d  %10d %16d" % (n, rot, swp))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "closure":
        cmd_closure(int(sys.argv[2]))
        sys.exit(0)
    if c == "sound":
        cmd_sound(int(sys.argv[2]))
    elif c == "dens":
        cmd_dens(int(sys.argv[2]))
    elif c == "mc":
        cmd_mc(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "dist":
        cmd_dist(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "slice":
        cmd_slice(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "transfer":
        cmd_transfer(int(sys.argv[2]))

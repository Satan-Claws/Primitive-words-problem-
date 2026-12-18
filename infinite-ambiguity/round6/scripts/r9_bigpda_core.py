"""r9_bigpda_core.py -- independent implementation of the canonical cut set,
BIG, and the one-sided language L_big; plus the bounded-slice exponent sets
used in r9_bigpda.md.  Self-contained (shares no code with r8_density_pieces.py,
r9_bignocf_core.py, r9_ulp_core.py).

Cut rule used everywhere: the FORWARD rule of the brief.
  Delta > 0 : t is a cut iff S_s > S_t for every s in (t, t+n]   (S_{t+n}=S_t+Delta)
  Delta = 0 : t is a cut iff S_t is the cyclic minimum
  Delta < 0 : the cuts of swap(w)
BIG(w)  <=>  2*maxpiece(w) > n.

Commands
  verify N     exhaustive n<=N: soundness of BIG, and  BIG&{Delta>0} == Cyc(L_big)
  s3 M         exponent set of L_big and of BIG on a*b*a*,  check the closed forms
  s4 M         exponent set of BIG on a*b*a*b*, dumped to a file
  check4 M F   test a predicted closed form for BIG on a*b*a*b*
"""
import sys
from collections import deque
from itertools import product

TR = str.maketrans('ab', 'ba')


def swap(w):
    return w.translate(TR)


def pref(w):
    S = [0] * (len(w) + 1)
    for i, c in enumerate(w):
        S[i + 1] = S[i] + (1 if c == 'a' else -1)
    return S


def cuts(w):
    """sorted list of cut positions in [0,n)."""
    n = len(w)
    if n == 0:
        return []
    S = pref(w)
    D = S[n]
    if D < 0:
        return cuts(swap(w))
    if D == 0:
        m = min(S[:n])
        return [t for t in range(n) if S[t] == m]
    T = S + [S[t] + D for t in range(1, n + 1)]   # T[u], u in [0,2n]
    # monotone deque: indices increase front->back, T strictly decreases,
    # so the window minimum sits at the BACK (elements leave on the right).
    dq = deque()
    for s in range(2 * n - 1, n - 1, -1):          # window for t = n-1 : [n, 2n-1]
        while dq and T[dq[0]] >= T[s]:
            dq.popleft()
        dq.appendleft(s)
    res = []
    for t in range(n - 1, -1, -1):
        if T[t] < T[dq[-1]]:
            res.append(t)
        if t:                                      # slide to window [t, t+n-1]
            if dq and dq[-1] == t + n:
                dq.pop()
            while dq and T[dq[0]] >= T[t]:
                dq.popleft()
            dq.appendleft(t)
    return sorted(res)


def cuts_naive(w):
    n = len(w)
    if n == 0:
        return []
    S = pref(w)
    D = S[n]
    if D < 0:
        return cuts_naive(swap(w))
    if D == 0:
        m = min(S[:n])
        return [t for t in range(n) if S[t] == m]

    def X(u):
        q, r = divmod(u, n)
        return S[r] + q * D
    return [t for t in range(n) if all(X(s) > X(t) for s in range(t + 1, t + n + 1))]


def maxpiece(w):
    n = len(w)
    c = cuts(w)
    if not c:
        return 0
    if len(c) == 1:
        return n
    g = [c[i + 1] - c[i] for i in range(len(c) - 1)] + [n - c[-1] + c[0]]
    return max(g)


def BIG(w):
    return 2 * maxpiece(w) > len(w)


def in_Lbig(u):
    """u : S_t >= 1 for all t in [1,n], and max{t : S_t = 1} > n/2."""
    n = len(u)
    if n == 0:
        return False
    S = pref(u)
    if any(S[t] < 1 for t in range(1, n + 1)):
        return False
    m = max(t for t in range(1, n + 1) if S[t] == 1) if any(S[t] == 1 for t in range(1, n + 1)) else 0
    return 2 * m > n


def rots(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def primitive(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def words(n):
    for t in product('ab', repeat=n):
        yield ''.join(t)


def cmd_verify(N):
    bad = []
    nd = 0
    for n in range(1, N + 1):
        for w in words(n):
            if n <= 13:                      # cross-check the fast cut routine
                if cuts(w) != cuts_naive(w):
                    bad.append(('cuts', w))
            b = BIG(w)
            if b and not primitive(w):
                bad.append(('sound', w))
            if not primitive(w):
                nd += 1
            if pref(w)[n] > 0:
                c = any(in_Lbig(r) for r in rots(w))
                if c != b:
                    bad.append(('Lbig', w))
    print('verify n<=%d : %d non-primitive words seen, %d violations %s'
          % (N, nd, len(bad), bad[:3]))


def cmd_s3(M):
    """a^i b^j a^k : exponent sets of L_big and BIG, against the closed forms."""
    eL, eB, badL, badB = [], [], 0, 0
    for i in range(M + 1):
        for j in range(M + 1):
            for k in range(M + 1):
                w = 'a' * i + 'b' * j + 'a' * k
                if not w:
                    continue
                L = in_Lbig(w)
                B = BIG(w)
                # predicted
                pL = (i == j + 1 and j >= 1 and k <= 2 * j) or (i + j + k == 1 and j == 0)
                pB = (i + k <= 3 * j + 1 and j <= 3 * (i + k) + 1)
                if L != pL:
                    badL += 1
                if B != pB:
                    badB += 1
                if L:
                    eL.append((i, j, k))
                if B:
                    eB.append((i, j, k))
    kmaxL = max(k for _, _, k in eL)
    print('s3 M=%d : |E(L_big)|=%d (max k=%d) mismatches=%d ; |E(BIG)|=%d mismatches=%d'
          % (M, len(eL), kmaxL, badL, len(eB), badB))


def word4(i, j, k, l):
    return 'a' * i + 'b' * j + 'a' * k + 'b' * l


def cmd_s4(M, out):
    E = []
    for i in range(M + 1):
        for j in range(M + 1):
            for k in range(M + 1):
                for l in range(M + 1):
                    w = word4(i, j, k, l)
                    if w and BIG(w):
                        E.append((i, j, k, l))
    with open(out, 'w') as f:
        for x in E:
            f.write('%d %d %d %d\n' % x)
    print('s4 M=%d : |E| = %d written to %s' % (M, len(E), out))


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'verify':
        cmd_verify(int(sys.argv[2]))
    elif c == 's3':
        cmd_s3(int(sys.argv[2]))
    elif c == 's4':
        cmd_s4(int(sys.argv[2]), sys.argv[3])

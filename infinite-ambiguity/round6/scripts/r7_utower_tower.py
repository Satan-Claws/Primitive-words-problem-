"""Mixed T/U unbounded tower: deterministic decoder Phi and membership test.

a = +1, b = -1.  Delta(w) = #a - #b.
Phi(w):
  Delta > 0 : T-decoding. canonical rotation = one ending at a strict maximum.
              pieces f_1..f_D (D = Delta), f_j = z_j a with z_j in B.
              type letter 'a' iff z_j = eps, else 'b'   (C = 2);
              with cap C: letter = min(|f_j| // 2 + 1, C) ... see type_T_capped.
  Delta < 0 : swap and do the above.
  Delta = 0 : U-decoding. cut at the cyclic minima; pieces are excursions a.Dyck.b
              type letter 'a' iff piece = 'ab', else 'b'  (C = 2).
w in N  iff  the Phi-orbit reaches a one-letter word.
"""
import sys
from functools import lru_cache

def swap(w):
    return w.translate(str.maketrans('ab', 'ba'))

def delta(w):
    return w.count('a') - w.count('b')

def minrot(w):
    n = len(w)
    ww = w + w
    return min(ww[i:i + n] for i in range(n))

def canon_rot_T(w):
    """rotation ending at a strict maximum (all proper prefix sums < Delta)."""
    n = len(w); D = delta(w)
    assert D > 0
    ww = w + w
    for i in range(n):
        s = 0; ok = True
        for t in range(n - 1):
            s += 1 if ww[i + t] == 'a' else -1
            if s >= D:
                ok = False; break
        if ok:
            return ww[i:i + n]
    raise AssertionError('no canonical rotation')

def pieces_T(w):
    """w already canonical: split into first-passage pieces."""
    out = []; s = 0; lev = 0; start = 0
    for t, c in enumerate(w):
        s += 1 if c == 'a' else -1
        if s == lev + 1:
            lev += 1
            out.append(w[start:t + 1]); start = t + 1
    assert start == len(w), (w, out)
    return out

def canon_rot_U(w):
    """rotation starting just after a position attaining the cyclic minimum."""
    n = len(w)
    assert delta(w) == 0 and n > 0
    s = 0; best = None; bi = 0
    for t, c in enumerate(w):
        s += 1 if c == 'a' else -1
        if best is None or s < best:
            best = s; bi = t + 1
    return (w + w)[bi:bi + n]

def pieces_U(w):
    """w already canonical (Dyck, a opening): split at returns to 0."""
    out = []; s = 0; start = 0
    for t, c in enumerate(w):
        s += 1 if c == 'a' else -1
        assert s >= 0, w
        if s == 0:
            out.append(w[start:t + 1]); start = t + 1
    assert start == len(w)
    return out

def Phi(w, C=2):
    """type word of w (a necklace); returns a string over {a,b} (C=2)
       or over '1'..'C' when C > 2."""
    d = delta(w)
    if d < 0:
        w = swap(w); d = -d
    if d > 0:
        cw = canon_rot_T(w); ps = pieces_T(cw)
        sizes = [(len(p) + 1) // 2 for p in ps]       # |p| = 2s-1
    else:
        cw = canon_rot_U(w); ps = pieces_U(cw)
        sizes = [len(p) // 2 for p in ps]             # |p| = 2s
    if C == 2:
        return ''.join('a' if s == 1 else 'b' for s in sizes)
    return ''.join(chr(ord('a') + min(s, C) - 1) for s in sizes)

_memo = {}
def member(w, C=2):
    """w in the mixed unbounded tower?"""
    key = (minrot(w), C)
    if key in _memo:
        return _memo[key]
    if len(w) == 1:
        _memo[key] = True; return True
    if w == w[0] * len(w):           # unary, length >= 2 : stuck
        _memo[key] = False; return False
    v = Phi(w, C)
    if C > 2:
        # project the C-letter type word back to binary by a threshold map
        # (the tower uses h_s^{-1}; the identity choice s=2 is the binary map).
        # For the pure cap-C tower we recurse on the C-letter word directly,
        # which needs a C-letter decoder; we only use C=2 here.
        raise NotImplementedError
    r = member(v, C)
    _memo[key] = r
    return r

def primitive(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True

def gapword(gs):
    return ''.join('a' * g + 'b' for g in gs)

if __name__ == '__main__':
    import itertools
    # --- sanity: soundness and density ---
    for n in range(1, 19):
        bad = 0; acc = 0
        for bits in itertools.product('ab', repeat=n):
            w = ''.join(bits)
            if member(w):
                acc += 1
                if not primitive(w):
                    bad += 1; print('UNSOUND', w)
        print(f'n={n:2d} accepted={acc:7d} /2^n={acc/2**n:.4f} unsound={bad}')

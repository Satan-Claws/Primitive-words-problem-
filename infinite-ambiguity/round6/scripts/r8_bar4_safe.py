#!/usr/bin/env python3
"""r8_bar4 -- is there a position tuple sigma = (a,b,c,d) that is SAFE for all of T?

T = {1 y 0 y : y in {0,1}^*}.  A pump site is sigma = (a,b,c,d), 0<=a<=b<c<=d<=n,
(b,c) != (a,d), giving for w in T the pieces
    alpha=w[0,a) beta=w[a,b) gamma=w[b,c) delta=w[c,d) eps=w[d,n).
A grammar in CNF that uses sigma for the words of a set Y (same nonterminal A, same
four cut positions) puts into L(G) every recombination

    Z(c0,u,v,m) = alpha_{c0} beta_u^m gamma_v delta_u^m eps_{c0},   c0,u,v in Y, m >= 0.

sigma is "diag-safe" if Z(w,w,w,m) is primitive for all w in Y and all m != 1 tested;
"pair-safe"/"triple-safe" if every 2-/3-source recombination is primitive too.

If some sigma is triple-safe on ALL of T cap Sigma^n then the counting/pigeonhole
mechanism cannot conclude: the adversary puts every word in that one class.
"""
import sys, itertools

def primitive(s):
    n = len(s)
    if n <= 1:
        return n == 1
    for p in range(1, n // 2 + 1):
        if n % p:
            continue
        if s[:p] * (n // p) == s:
            return False
    return True

def Tset(n):
    h = n // 2
    out = []
    for m in range(1 << (h - 1)):
        y = format(m, '0%db' % (h - 1)) if h > 1 else ''
        out.append('1' + y + '0' + y)
    return out

def pieces(w, sig):
    a, b, c, d = sig
    return w[:a], w[a:b], w[b:c], w[c:d], w[d:]

def tuples(n):
    for a in range(n + 1):
        for b in range(a, n + 1):
            for c in range(b + 1, n + 1):          # inner span non-empty (CNF)
                for d in range(c, n + 1):
                    if (b, c) == (a, d):           # beta delta = empty: no pump
                        continue
                    yield (a, b, c, d)

def scan(n, MS, cap=None, verbose=False):
    T = Tset(n)
    diag, pair, triple = [], [], []
    Tc = T if cap is None else T[::max(1, len(T) // cap)]
    for sig in tuples(n):
        P = [pieces(w, sig) for w in T]
        Pc = [pieces(w, sig) for w in Tc]
        ok = True
        for (al, be, ga, de, ep) in P:
            for m in MS:
                if not primitive(al + be * m + ga + de * m + ep):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        diag.append(sig)
        # 2 sources: context+beta/delta from c0=u, gamma from v
        ok2 = True
        for (al, be, ga, de, ep) in P:
            for (_, _, ga2, _, _) in Pc:
                for m in MS + [1]:
                    if not primitive(al + be * m + ga2 + de * m + ep):
                        ok2 = False
                        break
                if not ok2:
                    break
            if not ok2:
                break
        if not ok2:
            continue
        pair.append(sig)
        # 3 sources
        ok3 = True
        for (al, _, _, _, ep) in Pc:
            for (_, be, _, de, _) in Pc:
                for (_, _, ga2, _, _) in Pc:
                    for m in MS + [1]:
                        if not primitive(al + be * m + ga2 + de * m + ep):
                            ok3 = False
                            break
                    if not ok3:
                        break
                if not ok3:
                    break
            if not ok3:
                break
        if ok3:
            triple.append(sig)
    return T, diag, pair, triple

if __name__ == '__main__':
    MS = [0, 2, 3, 4]
    cap = int(sys.argv[1])
    for n in [int(x) for x in sys.argv[2:]]:
        T, diag, pair, triple = scan(n, MS, cap=cap)
        ntup = sum(1 for _ in tuples(n))
        print('n=%2d |T|=%5d tuples=%6d diag-safe=%6d pair-safe=%6d triple-safe=%6d'
              % (n, len(T), ntup, len(diag), len(pair), len(triple)))
        print('   sample triple-safe:', triple[:14])
        bd = [t for t in triple if t[1] > t[0] and t[3] > t[2]]
        print('   triple-safe with beta,delta both non-empty: %d  e.g. %s' % (len(bd), bd[:10]))
        sys.stdout.flush()

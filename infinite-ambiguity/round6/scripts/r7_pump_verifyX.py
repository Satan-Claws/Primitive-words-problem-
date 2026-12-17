#!/usr/bin/env python3
"""Verify Theorem X (length-changing pumping rigidity) by exhaustive search.

w = 1 y 0 y in T, |w| = n, h = n/2.  Decomposition w = a b g d e with cuts
(A1,T1,A2,T2) = (|a|, |ab|, |abg|, |abgd|).  W = a b^i g d^i e, i != 1.
If W = v^q with v primitive, P = |v|:
   shift s(j) = 0 (j<T1), D1=(i-1)|b| (T1<=j<T2), D1+D2 (j>=T2)      [i>=2]
   for i=0 positions inside b,d are deleted; s(j) = 0,-|b|,-|b|-|d|.
   D(j) = h + s(j+h) - s(j) for surviving j in [0,h).
Claim (a): the maximal constant-D run containing j=0 (if 0 survives and h survives)
           has length <= P.
Claim (b): every maximal constant-D run of surviving j with length >= P has P | D.
"""
import sys
from itertools import product

def prim_period(s):
    L = len(s)
    for P in range(1, L+1):
        if L % P: continue
        if all(s[j] == s[j-P] for j in range(P, L)):
            return P
    return L

def check(n, imax=3):
    h = n//2
    bad = 0; hits = 0
    for Y in range(1 << (h-1)):
        w = [0]*n
        w[0] = 1; w[h] = 0
        for j in range(1, h):
            w[j] = (Y >> (j-1)) & 1
            w[h+j] = w[j]
        for A1 in range(n+1):
            for T1 in range(A1, n+1):
                for A2 in range(T1, n+1):
                    for T2 in range(A2, n+1):
                        lb, ld = T1-A1, T2-A2
                        if lb+ld == 0: continue
                        for i in [0] + list(range(2, imax+1)):
                            W = w[:A1] + w[A1:T1]*i + w[T1:A2] + w[A2:T2]*i + w[T2:]
                            if len(W) < 2: continue
                            P = prim_period(W)
                            if P == len(W): continue
                            hits += 1
                            D1, D2 = (i-1)*lb, (i-1)*ld
                            if i == 0:
                                dead = set(range(A1, T1)) | set(range(A2, T2))
                            else:
                                dead = set()
                            def s(j):
                                return 0 if j < T1 else (D1 if j < T2 else D1+D2)
                            # maximal runs of surviving j in [0,h) with constant D
                            runs = []
                            cur = None
                            for j in range(h):
                                if j in dead or (j+h) in dead:
                                    cur = None; continue
                                D = h + s(j+h) - s(j)
                                if cur is not None and cur[0] == D and cur[2] == j:
                                    cur[2] = j+1
                                else:
                                    cur = [D, j, j+1]; runs.append(cur)
                            for (D, lo, hi) in runs:
                                ln = hi-lo
                                if lo == 0:          # run containing j = 0
                                    if ln > P:
                                        bad += 1
                                        print("FAIL(a)", n, Y, (A1,T1,A2,T2), i, P, D, ln)
                                else:
                                    if ln >= P and D % P != 0:
                                        bad += 1
                                        print("FAIL(b)", n, Y, (A1,T1,A2,T2), i, P, D, ln)
                            if len(runs) > (3 if i >= 2 else 5):
                                bad += 1
                                print("FAIL(pieces)", n, Y, (A1,T1,A2,T2), i, len(runs))
    return hits, bad

for n in [4,6,8,10,12,14]:
    hits, bad = check(n)
    print(f"n={n}: power-pumps={hits}  violations={bad}")
    sys.stdout.flush()

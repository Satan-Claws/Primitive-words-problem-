#!/usr/bin/env python3
"""Excursion (U) operator for balanced words, and the mixed T/U tower.
a=0 (+1), b=1 (-1)."""
import sys
from functools import lru_cache

def delta(w):  # #a - #b
    return sum(1 if c==0 else -1 for c in w)

def is_prim(w):
    n=len(w)
    for d in range(1,n):
        if n%d: continue
        if all(w[i]==w[i%d] for i in range(n)): return False
    return True

def rot_min(w):
    """rotations of w, as tuples"""
    n=len(w); return [tuple(w[(i+r)%n] for i in range(n)) for r in range(n)]

def necklace(w):
    return min(rot_min(w))

# ---------- U: excursion decomposition of a balanced cyclic word ----------
def excursions(w):
    """w balanced. Rotate to a cyclic-minimum position; return list of excursion words
       (each = a . Dyck . b) in cyclic order starting at the first argmin."""
    n=len(w); assert delta(w)==0
    S=0; best=0; ts=0
    for t in range(1,n):
        S += 1 if w[t-1]==0 else -1
        if S<best: best=S; ts=t
    r=[w[(ts+i)%n] for i in range(n)]
    out=[]; cur=[]; lev=0
    for c in r:
        cur.append(c); lev += 1 if c==0 else -1
        if lev==0: out.append(tuple(cur)); cur=[]
    assert not cur
    return out

def typeword(exs, mode):
    """mode 'bin2': 0 if excursion==ab else 1.
       mode 'capC': semilength capped at C (alphabet 0..C-1)."""
    if mode=='bin2':
        return tuple(0 if len(e)==2 else 1 for e in exs)
    C=int(mode[3:])
    return tuple(min(len(e)//2, C)-1 for e in exs)

# ---------- T: first-passage decomposition (walk.md) ----------
def fp_pieces(w):
    """w with Delta != 0. swap if Delta<0, rotate to first argmax, cut into first-passage
       pieces. Returns list of pieces."""
    n=len(w); D=delta(w); assert D!=0
    sw = D<0
    v=[c^1 for c in w] if sw else list(w)
    S=0; best=0; ts=0
    for t in range(1,n):
        S += 1 if v[t-1]==0 else -1
        if S>best: best=S; ts=t
    r=[v[(ts+i)%n] for i in range(n)]
    out=[]; cur=[]; lev=0
    for c in r:
        cur.append(c); lev += 1 if c==0 else -1
        if lev==1: out.append(tuple(cur)); cur=[]; lev=0
    assert not cur, (w,out,cur)
    return out

def fp_typeword(w):
    return tuple(0 if len(p)==1 else 1 for p in fp_pieces(w))

def fp_typeword_cap(w, C):
    """size-refined type map for T: piece of length 2s-1 -> class min(s,C)."""
    return tuple(min((len(p)+1)//2, C) for p in fp_pieces(w))

# ---------- mixed tower ----------
def cert(w, depth, L0, mode='bin2', base=None):
    """True if w is certified by the depth-<=depth mixed T/U tower over the finite
       base F = all primitive words of length <= L0 (over the relevant alphabet)."""
    n=len(w)
    if n==0: return False
    if n<=L0:
        return is_prim(w)
    if depth==0: return False
    if delta(w)!=0:
        v=fp_typeword(w)
        if len(v)==n: return False      # no progress
        return cert(v, depth-1, L0, mode)
    else:
        exs=excursions(w)
        v=typeword(exs, mode)
        if len(v)>=n: return False
        if len(v)<=L0: return is_prim(v)
        return cert(v, depth-1, L0, mode)

def cert_neck(w, depth, L0, mode='bin2'):
    """cyclic version: certified if some rotation is."""
    # both T and U already canonicalize by rotation, so one call suffices
    return cert(tuple(w), depth, L0, mode)

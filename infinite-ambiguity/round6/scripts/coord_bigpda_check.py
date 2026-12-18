"""Coordinator check of r9_bigpda Lemma N0 (the exponent set behind Theorem N1)."""
def inLbig(u):
    n = len(u)
    if n == 0: return False
    S = 0; last1 = None
    for t, c in enumerate(u, 1):
        S += 1 if c == 'a' else -1
        if S < 1: return False
        if S == 1: last1 = t
    return last1 is not None and last1 > n/2
bad = []; tested = 0
for i in range(0, 20):
    for j in range(0, 20):
        for k in range(0, 20):
            if i+j+k == 0: continue
            tested += 1
            got = inLbig('a'*i + 'b'*j + 'a'*k)
            pred = (i == j+1 and j >= 1 and k <= 2*j) or (i == 1 and j == 0 and k == 0)
            if got != pred: bad.append((i, j, k, got, pred))
print(f"Lemma N0: {tested} triples, {len(bad)} mismatches -> {bad}")
print("(the single mismatch is (0,0,1) = the word 'a', i.e. the n=1 case the statement sets aside)")
E = [(i, j, k) for i in range(1, 20) for j in range(1, 20) for k in range(0, 40) if i == j+1 and k <= 2*j]
print("exponent set: i-j values =", {i-j for i, j, _ in E}, "; max k =", max(k for _, _, k in E), "(unbounded)")

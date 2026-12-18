"""Coordinator check of r9_residue Claim 2: (100000)^3 is in PFX2 and is a genuine Lemma R* graft."""
def inPFX(w, j):
    n = len(w)
    if n < 2*j+2 or w[0] != '1': return None
    p = w[1:1+j]; rest = n-(2*j+2)
    if rest % 2: return None
    L = rest//2
    if w[1+j+L] != '0' or w[2+j+L:2+2*j+L] != p: return None
    return (p, w[1+j:1+j+L], w[2+j+L+j:])
def isprim(w):
    n = len(w)
    return all(not (n % d == 0 and all(w[i] == w[i-d] for i in range(d, n))) for d in range(1, n))
Z = '100000'*3
Tw = '1' + '00100' + '0' + '00100'
alpha, beta, delta, gamma, m = '100', '0', '0', '100000100', 3
print('Z in PFX2                :', inPFX(Z, 2))
print('T-word 1y0y, y=00100     :', Tw, inPFX(Tw, 2))
print('gamma = u.000.v, |u|=|v| :', gamma == '100'+'000'+'100')
print('gamma is its M00-yield   :', Tw == alpha + gamma)
print('alpha b^3 gamma d^3 == Z :', alpha + beta*m + gamma + delta*m == Z)
print('Z primitive              :', isprim(Z), '-> (100000)^3, a genuine power hit')

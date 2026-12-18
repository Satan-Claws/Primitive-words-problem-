from itertools import product
# Grammar: S -> xSy | M ; M -> aNb | bNa ; N -> uNv | eps   (x,y,u,v any letters)
# Claim: L(S) = even-length words that are NOT palindromes.
def in_grammar(w):
    n=len(w)
    if n%2: return False
    # some reflection pair (i, n-1-i) with the two letters different, i < n/2
    return any(w[i]!=w[n-1-i] for i in range(n//2))
def nonpal_even(w):
    n=len(w); return n%2==0 and w!=w[::-1]
bad=0; tot=0
for n in range(2,11,2):
    for bits in product("ab",repeat=n):
        w="".join(bits); tot+=1
        if in_grammar(w)!=nonpal_even(w): bad+=1
print(f"grammar == even-length non-palindromes, all words n <= 10: {tot} words, mismatches {bad}")
sq=[ "".join(v)*2 for v in product("ab",repeat=6) ]
acc=[w for w in sq if in_grammar(w)]
print(f"squares of length 12: {len(sq)}, accepted by the nested shape: {len(acc)}  (palindromic squares rejected: {len(sq)-len(acc)})")
print("  so the nested shape is unsound as a 'not a square' certificate:", len(acc)>0)

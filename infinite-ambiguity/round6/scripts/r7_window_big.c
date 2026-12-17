/* r7_window_big.c  --  exhaustive check of the sharp window lemma at larger n.
 *
 * For every n given on the command line, enumerates all non-primitive words in
 * {0,1}^n (as 64-bit masks), and for every unordered pair x != y checks
 *
 *   (C+)   span(x xor y) >= n - (p + q - gcd(p,q)) + 1,     p=per(x), q=per(y)
 *   (gap)  every cyclic run of agreement has length <= p + q - gcd(p,q) - 1
 *
 * and reports the minimum one-window span and the minimum total length of a
 * cover of the difference set by two intervals.
 *
 * build:  cc -O2 -o r7_window_big r7_window_big.c
 * run:    ./r7_window_big 24 30
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int gcdi(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }

static int minperiod(uint64_t w, int n) {
    for (int p = 1; p <= n; p++) {
        int ok = 1;
        for (int i = p; i < n; i++)
            if (((w >> i) & 1ULL) != ((w >> (i - p)) & 1ULL)) { ok = 0; break; }
        if (ok) return p;
    }
    return n;
}

int main(int argc, char **argv) {
    int skipsq = (getenv("SKIPSQ") != NULL);
    for (int ai = 1; ai < argc; ai++) {
        int n = atoi(argv[ai]);
        if (n < 2 || n > 62) { printf("skip n=%d\n", n); continue; }
        /* enumerate non-primitive words */
        size_t cap = 1; for (int i = 0; i < n / 2 + 3; i++) cap *= 2;
        uint64_t *W = malloc(cap * sizeof(uint64_t));
        int *P = malloc(cap * sizeof(int));
        size_t cnt = 0;
        for (int p = 1; p < n; p++) {
            if (n % p) continue;
            for (uint64_t u = 0; u < (1ULL << p); u++) {
                /* u must be primitive: its minimal period must not properly divide p */
                int mp = minperiod(u, p);
                if (mp != p && p % mp == 0) continue;
                uint64_t w = 0;
                for (int k = 0; k < n / p; k++) w |= u << (k * p);
                W[cnt] = w; P[cnt] = p; cnt++;
            }
        }
        long long viol = 0, gviol = 0, skipped = 0;
        int minspan = n + 1, min2 = n + 1;
        uint64_t bx = 0, by = 0; int bp = 0, bq = 0;
        uint64_t full = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
        for (size_t i = 0; i < cnt; i++) {
            for (size_t j = i + 1; j < cnt; j++) {
                int p = P[i], q = P[j], g = gcdi(p, q);
                /* p = q = n/2 (two squares): span >= n/2+1 is immediate, skip when asked */
                if (skipsq && p == n / 2 && q == n / 2) { skipped++; continue; }
                uint64_t d = (W[i] ^ W[j]) & full;
                int lo = __builtin_ctzll(d);
                int hi = 63 - __builtin_clzll(d);
                int span = hi - lo + 1;
                int bound = n - (p + q - g) + 1;
                if (span < bound) {
                    if (viol < 3) printf("  n=%d VIOLATION C+ x=%llx y=%llx p=%d q=%d span=%d bound=%d\n",
                                         n, (unsigned long long)W[i], (unsigned long long)W[j], p, q, span, bound);
                    viol++;
                }
                if (span < minspan) { minspan = span; bx = W[i]; by = W[j]; bp = p; bq = q; }
                /* internal zero runs of d within [lo,hi]; wrap gap = lo + (n-1-hi) */
                int maxgap = lo + (n - 1 - hi);
                int best2 = span;
                int pos = lo;
                while (pos < hi) {
                    uint64_t rest = d >> pos;
                    /* skip ones */
                    int ones = __builtin_ctzll(~rest);
                    pos += ones;
                    if (pos > hi) break;
                    int zeros = __builtin_ctzll(d >> pos);
                    if (zeros > maxgap) maxgap = zeros;
                    if (span - zeros < best2) best2 = span - zeros;
                    pos += zeros;
                }
                if (maxgap > p + q - g - 1) {
                    if (gviol < 3) printf("  n=%d VIOLATION gap x=%llx y=%llx p=%d q=%d gap=%d bound=%d\n",
                                          n, (unsigned long long)W[i], (unsigned long long)W[j], p, q, maxgap, p + q - g - 1);
                    gviol++;
                }
                if (best2 < min2) min2 = best2;
            }
        }
        /* M(n) */
        int M = 0;
        for (int p = 1; p <= n / 2; p++) if (n % p == 0)
            for (int q = 1; q <= n / 2; q++) if (n % q == 0) {
                int v = p + q - gcdi(p, q); if (v > M) M = v;
            }
        printf("      (pairs skipped as p=q=n/2: %lld)\n", skipped);
        printf("n=%2d  #nonprim=%zu  M=%d  n-M+1=%d  min1win=%d  min2win=%d  n/3+1=%d  violC+=%lld violgap=%lld\n",
               n, cnt, M, n - M + 1, minspan, min2, n / 3 + 1, viol, gviol);
        printf("      extremal pair: x=");
        for (int t = 0; t < n; t++) putchar('0' + (int)((bx >> t) & 1));
        printf(" y=");
        for (int t = 0; t < n; t++) putchar('0' + (int)((by >> t) & 1));
        printf("  p=%d q=%d\n", bp, bq);
        free(W); free(P);
    }
    return 0;
}

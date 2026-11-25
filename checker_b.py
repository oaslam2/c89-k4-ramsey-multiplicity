#!/usr/bin/env python3
"""Checker B. Independent exact evaluation of the monochromatic-K4 density of a step graphon.

usage: checker_b.py certificate.json.gz automorphisms.json [expected_num/expected_den]

Written separately from checker A and by a different method:
  * symmetry is used only at the level of single blocks (A also uses pairs): the supplied permutations
    are verified to preserve R entrywise, blocks are grouped by union-find, and for one block i per
    group the FULL inner sum over all j, k, l is computed;
  * arithmetic is modular: T_i = sum_{j,k,l} X_ij X_ik X_il X_jk X_jl X_kl is computed modulo seven
    31-bit primes; six are combined by CRT (product > 2 * bound on N) and the seventh is a check;
  * one matrix product per (i, colour, limb) is done in float64 as an exact integer product: every
    entry is a sum of at most m = 3840 products of integers below 2^20 and at most 2^20, hence
    below 2^52 < 2^53, so no rounding occurs (asserted). Everything else is int64 / Python int.
c4 = N / (m^4 D^6),  N = sum_i |group(i)| * (T_i[R] + T_i[D - R]).
"""
import gzip, json, sys, time
from fractions import Fraction
from math import prod
import numpy as np

d = json.load(gzip.open(sys.argv[1]))
assert d['schema'] == 'rational-step-graphon-v1'
D = int(d['edge_probability_denominator']); R = np.array(d['red_probability_numerators'], dtype=np.int64)
m = R.shape[0]
assert R.shape == (m, m) and np.array_equal(R, R.T) and R.min() >= 0 and R.max() <= D
assert len(d['block_weights']) == m and len(set(Fraction(w) for w in d['block_weights'])) == 1
assert D == 1 << 20 and m * D * (D - 0) < 2 ** 53            # exactness bound for the float64 product
gens = [np.array(g, dtype=np.int64) for g in json.load(open(sys.argv[2]))]
for g in gens:
    assert np.array_equal(np.sort(g), np.arange(m)), "not a permutation"
    assert np.array_equal(R[g][:, g], R), "not an automorphism"
grp = list(range(m))
def root(a):
    while grp[a] != a: a = grp[a]
    return a
for g in gens:
    for a in range(m):
        ra, rb = root(a), root(int(g[a]))
        if ra != rb: grp[max(ra, rb)] = min(ra, rb)
roots = np.array([root(a) for a in range(m)])
reps, sizes = np.unique(roots, return_counts=True)
assert sizes.sum() == m

def is_prime(n):
    if n < 2 or n % 2 == 0: return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0: return False
        f += 2
    return True
PR = []; q = 2 ** 31 - 1
while len(PR) < 7:
    if is_prime(q): PR.append(q)
    q -= 2
bound = 2 * m ** 4 * D ** 6
assert prod(PR[:6]) > 2 * bound
MASK = (1 << 20) - 1
res = [0] * 7; t0 = time.time()
for n_done, (i, sz) in enumerate(zip(reps, sizes)):
    for X in (R, D - R):
        K = np.nonzero(X[i])[0]
        a = X[i, K]; Y = X[np.ix_(K, K)]
        V = Y * a[None, :]                                  # V_jk = X_jk X_ik  <= 2^40, exact int64
        Yf = Y.astype(np.float64)
        Ulo = (V & MASK).astype(np.float64) @ Yf            # exact: < 3840 * 2^20 * 2^20 < 2^52
        Uhi = (V >> 20).astype(np.float64) @ Yf             # exact: V >> 20 <= 2^20
        assert Ulo.max() < 2 ** 53 and Uhi.max() < 2 ** 53
        Ulo = Ulo.astype(np.int64); Uhi = Uhi.astype(np.int64)
        for t, p in enumerate(PR):
            U = (Ulo % p + (Uhi % p) * ((1 << 20) % p)) % p   # U_jl = sum_k V_jk Y_kl  (mod p)
            rows = ((U * (V % p)) % p).sum(axis=1) % p        # sum_l U_jl V_jl
            T = int(((rows * (a % p)) % p).sum() % p)         # sum_j X_ij * rows_j
            res[t] = (res[t] + int(sz) * T) % p
    if n_done % 16 == 0: print(f"  {n_done + 1}/{len(reps)} groups, {time.time() - t0:.0f}s", file=sys.stderr, flush=True)
M = prod(PR[:6]); N = 0
for r, p in zip(res[:6], PR[:6]):
    Mi = M // p; N = (N + r * Mi * pow(Mi, -1, p)) % M
assert 0 <= N <= bound and N % PR[6] == res[6], "check prime failed"
c4 = Fraction(N, m ** 4 * D ** 6)
print(f"m={m} D={D} gens={len(gens)} block groups={len(reps)}")
print(f"N = {N}")
print(f"c4 = {c4.numerator}/{c4.denominator}")
print(f"c4 = 0.{c4.numerator * 10 ** 30 // c4.denominator:030d}... (truncated, integer division)")
if len(sys.argv) > 3:
    e = Fraction(*map(int, sys.argv[3].split('/')))
    print("MATCHES expected value" if e == c4 else "DOES NOT MATCH expected value")
    sys.exit(0 if e == c4 else 1)

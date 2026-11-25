#!/usr/bin/env python3
"""Control: on small random step graphons (with and without symmetry) both checkers must equal a
brute-force sum over all m^4 block 4-tuples done with Python integers; a non-automorphism must be rejected."""
import gzip, json, os, random, subprocess, sys, tempfile
from fractions import Fraction
here = os.path.dirname(os.path.abspath(__file__)); D = 1 << 20; random.seed(89)
def brute(R):
    m = len(R); N = 0
    for X in (R, [[D - x for x in r] for r in R]):
        for i in range(m):
            for j in range(m):
                for k in range(m):
                    for l in range(m):
                        N += X[i][j] * X[i][k] * X[i][l] * X[j][k] * X[j][l] * X[k][l]
    return Fraction(N, m ** 4 * D ** 6)
def run(R, gens, expect_ok=True):
    tmp = tempfile.mkdtemp(); c = os.path.join(tmp, 'c.json.gz'); g = os.path.join(tmp, 'g.json')
    json.dump({'schema': 'rational-step-graphon-v1', 'block_weights': [1] * len(R), 'edge_probability_denominator': D,
               'red_probability_numerators': R}, gzip.open(c, 'wt')); json.dump(gens, open(g, 'w'))
    e = brute(R); arg = f"{e.numerator}/{e.denominator}"
    for chk in ('checker_a.py', 'checker_b.py'):
        r = subprocess.run([sys.executable, os.path.join(here, chk), c, g, arg], capture_output=True)
        assert (r.returncode == 0) == expect_ok, (chk, r.stdout, r.stderr)
    return e
# 1. no symmetry
m = 9; R = [[0] * m for _ in range(m)]
for i in range(m):
    for j in range(i, m): R[i][j] = R[j][i] = random.choice([0, D, random.randint(0, D)])
print('no symmetry      ', run(R, []))
# 2. circulant, with rotation and reflection
m = 12; c = [random.choice([0, D, random.randint(0, D)]) for _ in range(m // 2 + 1)]
R = [[c[min((i - j) % m, (j - i) % m)] for j in range(m)] for i in range(m)]
print('dihedral symmetry', run(R, [[(i + 1) % m for i in range(m)], [(-i) % m for i in range(m)]]))
# 3. a wrong "automorphism" must be rejected
R[0][1] = R[1][0] = (R[0][1] + 1) % D
run(R, [[(i + 1) % m for i in range(m)]], expect_ok=False); print('false automorphism rejected by both')
print('ALL CONTROLS PASS')

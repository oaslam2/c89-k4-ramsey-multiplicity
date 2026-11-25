#!/usr/bin/env python3
"""Checker A (driver). Exact monochromatic-K4 density of a step graphon certificate.

usage: checker_a.py certificate.json.gz automorphisms.json [expected_num/expected_den]

Certificate: schema rational-step-graphon-v1 (m equal-weight blocks, red probability R_ij / D).
The density is c4 = N / (m^4 D^6) with N the integer computed by checker_a_kernel.c (integers only;
see the comment there for the verified use of symmetry). This driver only parses, repacks, sums the
kernel's partial sums with Python integers and prints the reduced fraction. Standard library only.
"""
import gzip, json, struct, subprocess, sys, os, tempfile
from fractions import Fraction
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(gzip.open(sys.argv[1]))
assert d['schema'] == 'rational-step-graphon-v1'
D = int(d['edge_probability_denominator']); R = d['red_probability_numerators']; m = len(R)
assert len(set(Fraction(x) for x in d['block_weights'])) == 1 and len(d['block_weights']) == m
assert all(len(r) == m for r in R) and all(isinstance(x, int) and 0 <= x <= D for r in R for x in r)
gens = json.load(open(sys.argv[2]))
assert all(sorted(g) == list(range(m)) for g in gens)
exe = os.path.join(tempfile.mkdtemp(), 'checker_a_kernel')
subprocess.check_call(['gcc', '-O3', '-march=native', '-fopenmp', '-o', exe, os.path.join(here, 'checker_a_kernel.c')])
binf = exe + '.in'
with open(binf, 'wb') as f:
    f.write(struct.pack('<3I', m, D, len(gens)))
    for r in R: f.write(struct.pack('<%dI' % m, *r))
    for g in gens: f.write(struct.pack('<%dI' % m, *g))
out = subprocess.run([exe, binf], stdout=subprocess.PIPE, check=True).stdout.decode().split('\n')
N = 0; cover = 0; ended = False
for line in out:
    t = line.split()
    if not t: continue
    if t[0] == 'END': ended = True; continue
    i, size, c = int(t[0]), int(t[1]), int(t[2])
    part = sum(int(t[3 + k], 16) << (32 * (3 - k)) for k in range(4))
    N += size * part
    if c == 0: cover += size
assert ended and cover == m, "kernel output incomplete"
c4 = Fraction(N, m ** 4 * D ** 6)
print(f"m={m} D={D} gens={len(gens)}")
print(f"N = {N}")
print(f"c4 = {c4.numerator}/{c4.denominator}")
q = c4.numerator * 10 ** 30 // c4.denominator
print(f"c4 = 0.{q:030d}... (truncated, integer division)")
if len(sys.argv) > 3:
    a, b = sys.argv[3].split('/'); e = Fraction(int(a), int(b))
    print("MATCHES expected value" if e == c4 else "DOES NOT MATCH expected value")
    sys.exit(0 if e == c4 else 1)

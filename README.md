# C_89 (Ramsey multiplicity constant of K4): upper bound 0.0301388385

**Status.** Candidate. Self-hosted. Verification listed below; the symmetry-free run is still in progress. No human mathematician has refereed it.

**Result.** The step graphon in `c89_stepgraphon_3840_D20.json.gz` (schema `rational-step-graphon-v1`: 3840 blocks of
equal weight, red-edge probability R_ij / 2^20 between blocks i and j, blue inside blocks) has monochromatic-K4
density exactly

    6805200387067290866396884884379290943985215243 / 225795045135122559308049147510564660248051712000
    = 0.030138838445258415...

so C_89 <= 0.0301388385. The previous best was 0.0301388794 (J. SK 2026, exact value 0.030138879313255980...).
Exact margin:

    2460744361322712653101755424465977666013 / 60212012036032682482146439336150576066147123200 = 4.0868e-8

**Provenance.** This is a further refinement of the 3840-block step graphon of J. SK
(github.com/JeetuSK0808/tao-constants-certificates, commit `3d9431a`, `c89-k4-ramsey-multiplicity/`), which is
itself a gradient refinement of the witness of L. Van Seters and M. Jothimani (github.com/lukevs/k4-ramsey,
commit `2cf216b`). Block structure and weights are unchanged. Nothing new was introduced beyond a larger search:

- The SK matrix has a permutation symmetry group of order 16000 acting on the blocks, with 128 orbits on blocks
  and 88352 orbits on unordered block pairs. Seven generators are in `automorphisms.json`.
- SK moved 16045 groups of block pairs for 120 projected-gradient steps. Here every pair orbit is its own variable
  (88352 variables, bounds [0, 1]) and L-BFGS-B is run from the SK point: 260 function evaluations, about
  75 minutes on 2 cores. The result is rounded to multiples of 2^-20.
- The search had not converged when it was stopped, so further descent in this family is available.

**Verification.**

| Check | Uses symmetry | Written by | Result |
| --- | --- | --- | --- |
| `checker_a.py` + `checker_a_kernel.c` (integers only, 128-bit accumulators) | yes, after verifying each generator entrywise | same agent as the search | fraction above |
| `checker_b.py` (modular arithmetic, CRT, check prime) | yes, block orbits only | same agent, written separately | fraction above |
| SK's `exact_eval.py`, unchanged, on this certificate | no | J. SK | IN PROGRESS as of 25 Nov 2026 (1 of 10 primes done; about 25 h on 2 cores). This file will be updated with the outcome. |
| Blind replay from the certificate file and `automorphisms.json` alone | yes, after verifying each generator entrywise; plus 220 random ordered block pairs with no symmetry | separate agent with no access to the checkers | fraction above, 0 mismatches |

Both checkers also reproduce the SK fraction exactly from the SK file, agree with brute-force enumeration on small
step graphons, and reject a false symmetry (`test_small.py`).

```bash
python3 checker_a.py c89_stepgraphon_3840_D20.json.gz automorphisms.json   # gcc with OpenMP, about 3 min
python3 checker_b.py c89_stepgraphon_3840_D20.json.gz automorphisms.json   # numpy, about 8 min
```

The certificate is in SK's format, so SK's symmetry-free evaluator runs on it with no changes:

```bash
python3 exact_eval.py c89_stepgraphon_3840_D20.json.gz
```

**Known limits.**

- Incremental: a longer optimisation of a known construction. The lower bound 0.0296 is untouched.
- Both checkers in this repository were written by one AI agent in one session. Treat the symmetry-free run and
  any outside replay as the real evidence.
- `checker_b.py` does one matrix product in float64 on integers below 2^52. It is exact and asserted, but not
  literally float-free. `checker_a` is.

**Files.** `c89_stepgraphon_3840_D20.json.gz` (sha256 in `SHA256SUMS.txt`), `automorphisms.json`, `checker_a.py`,
`checker_a_kernel.c`, `checker_b.py`, `test_small.py`, `search/` (the search scripts and log), `results/` (checker outputs), `blind_replay/` (the separate agent's evaluator).

**AI use.** The search, both checkers and this note were produced by Claude (Anthropic, Claude Fable 5.2) agents,
directed by Owais Aslam (VouchAPI). The targets were chosen from the public list by the same system.

**Licence.** MIT for code. The certificate is a derivative of the SK and Van Seters-Jothimani witnesses (both
public repositories); see their licences.

# Find automorphisms (block permutations g with R[g(i),g(j)] = R[i,j]) by individualisation-refinement.
# Search aid only: every permutation written out is re-verified exactly by the checkers.
import numpy as np, sys, json, time
R = np.load(sys.argv[1]).astype(np.int64); m = R.shape[0]
M64 = np.uint64(0xFFFFFFFFFFFFFFFF)
def mix(x):
    x = x.astype(np.uint64)
    x ^= x >> np.uint64(33); x *= np.uint64(0xff51afd7ed558ccd); x ^= x >> np.uint64(33)
    x *= np.uint64(0xc4ceb9fe1a85ec53); x ^= x >> np.uint64(33); return x
Rh = mix(R.astype(np.uint64) + np.uint64(12345))
def refine(col):
    n = len(np.unique(col))
    while True:
        s = mix(Rh ^ mix(col)[None, :] * np.uint64(0x9E3779B97F4A7C15)).sum(axis=1, dtype=np.uint64)
        col = mix(col * np.uint64(31) + s)
        n2 = len(np.unique(col))
        if n2 == n: return col
        n = n2
base = refine(np.zeros(m, dtype=np.uint64))
print('base cells', len(np.unique(base)), flush=True)
def indiv(col, v, tag):
    c = col.copy(); c[v] = mix(np.array([c[v] + np.uint64(777 + tag)]))[0]; return refine(c)
def is_aut(p): return np.array_equal(R[np.ix_(p, p)], R)
def try_map(seq_a, colA, colB, depth=0):
    # colA discrete? then match
    ua = np.unique(colA)
    if len(ua) == m:
        if not np.array_equal(np.sort(colA), np.sort(colB)): return None
        oa = np.argsort(colA); ob = np.argsort(colB); p = np.empty(m, dtype=np.int64); p[oa] = ob
        return p if is_aut(p) else None
    if not np.array_equal(np.sort(colA), np.sort(colB)): return None
    # pick a cell: smallest non-singleton, lowest colour
    vals, cnt = np.unique(colA, return_counts=True)
    ok = cnt > 1; c = vals[ok][np.argmin(cnt[ok])]
    a = np.nonzero(colA == c)[0][0]
    A2 = indiv(colA, a, depth)
    for b in np.nonzero(colB == c)[0]:
        p = try_map(seq_a, A2, indiv(colB, b, depth), depth + 1)
        if p is not None: return p
    return None
parent = list(range(m))
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
gens = []
def add(p):
    gens.append(p)
    for i in range(m):
        a, b = find(i), find(int(p[i]))
        if a != b: parent[a] = b
def norb(): return len({find(i) for i in range(m)})
t0 = time.time()
target = len(np.unique(base))
c0 = indiv(base, 0, 0)
print('cells after individualising 0:', len(np.unique(c0)), flush=True)
rounds = 0
while norb() > target and rounds < 400:
    rounds += 1
    # pick two vertices in the same base cell but different current orbits
    done = False
    order = np.argsort(base, kind='stable')
    for idx in range(m - 1):
        i, j = int(order[idx]), int(order[idx + 1])
        if base[i] == base[j] and find(i) != find(j):
            p = try_map(None, indiv(base, i, 0), indiv(base, j, 0), 1)
            if p is None:
                print('no map', i, j, flush=True); continue
            add(p); done = True
            print(f'gen {len(gens)}: {i}->{j} orbits={norb()} t={time.time()-t0:.0f}s', flush=True)
            break
    if not done: break
print('final orbits', norb(), 'target', target, 'gens', len(gens))
json.dump([p.tolist() for p in gens], open(sys.argv[2], 'w'))

# Extend the generator list until stabiliser orbits match the refinement cells (search aid only).
import numpy as np, sys, json, time
sys.argv = [sys.argv[0]] + sys.argv[1:]
R = np.load(sys.argv[1]).astype(np.int64); m = R.shape[0]
gens = [np.array(g) for g in json.load(open(sys.argv[2]))]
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
def indiv(col, v, tag):
    c = col.copy(); c[v] = mix(np.array([c[v] + np.uint64(777 + tag)]))[0]; return refine(c)
def is_aut(p): return np.array_equal(R[np.ix_(p, p)], R)
def try_map(colA, colB, depth=0):
    if not np.array_equal(np.sort(colA), np.sort(colB)): return None
    vals, cnt = np.unique(colA, return_counts=True)
    if len(vals) == m:
        oa = np.argsort(colA); ob = np.argsort(colB); p = np.empty(m, dtype=np.int64); p[oa] = ob
        return p if is_aut(p) else None
    ok = cnt > 1; c = vals[ok][np.argmin(cnt[ok])]
    a = np.nonzero(colA == c)[0][0]
    A2 = indiv(colA, a, depth)
    for b in np.nonzero(colB == c)[0]:
        p = try_map(A2, indiv(colB, b, depth), depth + 1)
        if p is not None: return p
    return None
def stab_orbits(v):
    # Schreier generators of Stab(v), then orbits on blocks
    tr = {v: np.arange(m)}; queue = [v]; sg = []
    while queue:
        x = queue.pop()
        for g in gens:
            y = int(g[x]); gx = g[tr[x]]
            if y not in tr: tr[y] = gx; queue.append(y)
            else:
                inv = np.empty(m, dtype=np.int64); inv[tr[y]] = np.arange(m)
                s = inv[gx]
                if not np.array_equal(s, np.arange(m)): sg.append(s)
    lab = np.arange(m)
    while True:
        new = lab.copy()
        for s in sg:
            new = np.minimum(new, new[s]); 
            inv = np.empty(m, dtype=np.int64); inv[s] = np.arange(m); new = np.minimum(new, new[inv])
        if np.array_equal(new, lab): break
        lab = new
    return lab, len(tr)
base = refine(np.zeros(m, dtype=np.uint64))
t0 = time.time()
vs = [int(a) for a in sys.argv[4:]] or [0]
for v in vs:
    cv = indiv(base, v, 0)
    while True:
        lab, osz = stab_orbits(v)
        ncell = len(np.unique(cv)); norb = len(np.unique(lab))
        print(f'v={v} orbit size {osz} stab orbits {norb} cells {ncell} gens {len(gens)} t={time.time()-t0:.0f}s', flush=True)
        if norb == ncell: break
        order = np.argsort(cv, kind='stable'); found = False
        for idx in range(m - 1):
            a, b = int(order[idx]), int(order[idx + 1])
            if cv[a] == cv[b] and lab[a] != lab[b]:
                p = try_map(indiv(cv, a, 1), indiv(cv, b, 1), 2)
                if p is not None and p[v] == v:
                    gens.append(p); found = True; break
                else: print('fail', a, b, flush=True)
        if not found: break
json.dump([np.asarray(p).tolist() for p in gens], open(sys.argv[3], 'w'))

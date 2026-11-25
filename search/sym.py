# Search-side symmetry bookkeeping (not part of either checker).
import numpy as np, json
def group_elements(gens, m, cap=200000):
    gens = [np.asarray(g, dtype=np.int32) for g in gens]
    ident = np.arange(m, dtype=np.int32)
    seen = {ident.tobytes()}; elems = [ident]; frontier = [ident]
    while frontier:
        nxt = []
        for p in frontier:
            for g in gens:
                q = g[p]
                b = q.tobytes()
                if b not in seen:
                    seen.add(b); elems.append(q); nxt.append(q)
                    assert len(elems) <= cap
        frontier = nxt
    return np.array(elems)
def pair_orbits(P, m):
    """P: |G| x m. Returns block reps, L (m x m unordered-orbit id), reps list [(i,j)], counts n_o (ordered pairs)."""
    G = P.shape[0]
    blab = P.min(axis=0)                       # orbit label of each block = min image
    reps = np.unique(blab)
    L = -np.ones((m, m), dtype=np.int64); nid = 0; first = []
    for i in reps:
        St = P[P[:, i] == i]
        jl = St.min(axis=0)                    # Stab(i)-orbit label of j
        u, inv = np.unique(jl, return_inverse=True)
        ids = nid + inv; nid += len(u)
        first += [(int(i), int(j)) for j in u]
        L[P[:, i][:, None], P] = ids[None, :]
    assert L.min() >= 0
    # merge (i,j) with (j,i)
    par = np.arange(nid)
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    ab = np.unique(np.stack([L.ravel(), L.T.ravel()], 1), axis=0)
    for a, b in ab:
        ra, rb = find(a), find(b)
        if ra != rb: par[max(ra, rb)] = min(ra, rb)
    root = np.array([find(x) for x in range(nid)])
    u, inv = np.unique(root, return_inverse=True)
    Lu = inv[L]
    rp = [first[r] for r in u]
    cnt = np.bincount(Lu.ravel(), minlength=len(u))
    return reps, Lu.astype(np.int32), rp, cnt
if __name__ == '__main__':
    import sys
    R = np.load(sys.argv[1]); m = R.shape[0]
    gens = json.load(open(sys.argv[2]))
    P = group_elements(gens, m); print('group order', len(P))
    reps, L, rp, cnt = pair_orbits(P, m)
    print('block orbits', len(reps), 'unordered pair orbits', len(rp), 'diag orbits', sum(1 for i, j in rp if i == j))
    # consistency: R constant on orbits
    x = np.zeros(len(rp), dtype=np.int64); x[L.ravel()] = R.ravel()
    assert np.array_equal(x[L], R); print('R constant on orbits: ok; fractional vars', int(((x > 0) & (x < R.max())).sum()))
    np.savez_compressed(sys.argv[3], P=P, L=L, rp=np.array(rp), cnt=cnt, reps=reps)

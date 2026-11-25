# Float64 search: L-BFGS-B over all unordered pair orbits of the verified symmetry group (search only;
# nothing here is trusted -- candidates are rounded and passed to the exact checkers).
import numpy as np, sys, time, json
from scipy.optimize import fmin_l_bfgs_b
R0 = np.load(sys.argv[1]); m = R0.shape[0]; D = 1 << 20
z = np.load(sys.argv[2]); L = z['L']; rp = z['rp']; cnt = z['cnt'].astype(np.float64); P = None
nv = len(rp); budget = float(sys.argv[4]); t_start = time.time()
x0 = np.zeros(nv); x0[L.ravel()] = R0.ravel() / D
if len(sys.argv) > 5: x0 = np.load(sys.argv[5])
byrep = {}
for o, (i, j) in enumerate(rp): byrep.setdefault(int(i), []).append((o, int(j)))
byrep = {i: (np.array([a for a, _ in v]), np.array([b for _, b in v])) for i, v in byrep.items()}
m4 = float(m) ** 4
def evaluate(x, both):
    """both: boolean mask of orbits needing both colours (gradient)."""
    W = x[L]; Wb = 1.0 - W
    SR = np.zeros(nv); SB = np.zeros(nv)
    for i, (os_, js) in byrep.items():
        for A, S, need in ((W, SR, (x[os_] > 0) | both[os_]), (Wb, SB, (x[os_] < 1) | both[os_])):
            if not need.any(): continue
            K = np.nonzero(A[i])[0]; jj = js[need]
            V = A[np.ix_(jj, K)] * A[i, K]
            S[os_[need]] = np.einsum('jk,jk->j', V @ A[np.ix_(K, K)], V)
    f = float(np.dot(cnt, x * SR + (1 - x) * SB)) / m4
    g = 6.0 * cnt * (SR - SB) / m4
    return f, g
log = open(sys.argv[3] + '.log', 'a')
def say(*a):
    s = ' '.join(str(t) for t in a); print(s, flush=True); log.write(s + '\n'); log.flush()
t0 = time.time(); f0, g0 = evaluate(x0, np.ones(nv, bool))
say(f'start f={f0:.15f} full eval {time.time()-t0:.0f}s nv={nv}')
x = x0.copy(); f = f0; g = g0; SC = 1e6
rs = np.sqrt(cnt)
outer = 0
while time.time() - t_start < budget:
    outer += 1
    inward = ((x <= 0) & (g < 0)) | ((x >= 1) & (g > 0))
    frac = (x > 0) & (x < 1)
    # free set: fractional vars plus bound vars with inward gradient
    free = frac | inward
    pg = np.where(free, g, 0.0)
    say(f'outer {outer}: f={f:.15f} gain_vs_start={f0-f:.3e} frac={int(frac.sum())} inward_at_bound={int(inward.sum())} '
        f'|pg|/rs={np.linalg.norm(pg/rs):.3e} t={time.time()-t_start:.0f}s')
    idx = np.nonzero(free)[0]
    if len(idx) == 0: break
    state = {'n': 0, 'best': f, 'bx': x.copy()}
    def fun(y):
        if time.time() - t_start > budget: raise TimeoutError
        xx = x.copy(); xx[idx] = np.clip(y / rs[idx], 0, 1)
        t1 = time.time(); ff, gg = evaluate(xx, free); state['n'] += 1
        if ff < state['best']:
            state['best'] = ff; state['bx'] = xx.copy(); np.save(sys.argv[3] + '.npy', xx)
        say(f'  eval {state["n"]}: f={ff:.15f} best={state["best"]:.15f} ({time.time()-t1:.0f}s)')
        return SC * ff, SC * gg[idx] / rs[idx]
    try:
        fmin_l_bfgs_b(fun, x[idx] * rs[idx], bounds=[(0.0, r) for r in rs[idx]], m=20, factr=1.0, pgtol=1e-16,
                      maxfun=int(sys.argv[6]) if len(sys.argv) > 6 else 40)
    except TimeoutError:
        pass
    x = state['bx']
    if time.time() - t_start > budget: break
    f, g = evaluate(x, np.ones(nv, bool))
    np.save(sys.argv[3] + '.npy', x)
say(f'done best f={min(f, state["best"]):.15f} total gain {f0-min(f, state["best"]):.3e}')

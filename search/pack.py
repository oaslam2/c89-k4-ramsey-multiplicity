# Round a search point to denominator 2^20 and write a certificate in the rational-step-graphon-v1 schema.
import numpy as np, sys, json, gzip
z = np.load(sys.argv[1]); L = z['L']; x = np.load(sys.argv[2]); D = 1 << 20
r = np.rint(np.clip(x, 0, 1) * D).astype(np.int64); R = r[L]
assert np.array_equal(R, R.T)
m = R.shape[0]
with gzip.GzipFile(sys.argv[3], 'wb', mtime=0) as f:
    f.write(json.dumps({'schema': 'rational-step-graphon-v1', 'block_weights': [1] * m,
                        'edge_probability_denominator': D, 'red_probability_numerators': R.tolist()},
                       separators=(',', ':')).encode())
print('written', sys.argv[3], 'fractional entries', int(((R > 0) & (R < D)).sum()), 'distinct', len(np.unique(R)), 'diag max', int(np.diag(R).max()))

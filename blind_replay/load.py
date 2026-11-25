import gzip,json,numpy as np
from fractions import Fraction
d=json.load(gzip.open('../c89_stepgraphon_3840_D20.json.gz'))
print(d['schema'], d['edge_probability_denominator'], len(d['block_weights']), set(d['block_weights']))
R=d['red_probability_numerators']
print(len(R), set(len(r) for r in R), all(type(x) is int for r in R for x in r))
A=np.array(R,dtype=np.int64)
print('min',A.min(),'max',A.max(),'sym',(A==A.T).all(),'diag zero',(np.diag(A)==0).all())
print('distinct values',len(np.unique(A)), 'zeros offdiag',(A==0).sum()-3840, 'full',(A==2**20).sum())
np.save('R.npy',A)
a=json.load(open('../automorphisms.json'))
P=np.array(a,dtype=np.int64); print(P.shape)
ok=[]
for p in P:
    assert sorted(p.tolist())==list(range(3840))
    ok.append(bool((A[np.ix_(p,p)]==A).all()))
print(ok)
np.save('P.npy',P)
c=Fraction(6805200387067290866396884884379290943985215243,225795045135122559308049147510564660248051712000)
print(float(c), c.denominator==225795045135122559308049147510564660248051712000)
from sympy import factorint
print(factorint(c.denominator))
print(c < Fraction(30138879313255980,10**18), float(Fraction(30138879313255980,10**18)-c))

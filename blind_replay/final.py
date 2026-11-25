import numpy as np
from fractions import Fraction
N=3840; D=1<<20
A=np.load('R.npy'); P=np.load('P.npy'); lab=np.load('lab.npy')
reps=[int(x) for x in open('reps.txt').read().split()]
raw=np.fromfile('all.bin',dtype='<u8').reshape(len(reps),2,N,2)
def q(ri,c,j): return int(raw[ri,c,j,0])+(int(raw[ri,c,j,1])<<64)
def col(c,i,j): 
    r=int(A[i,j]); return r if c==0 else (D if i==j else D-r)
tot=[0,0]; ridx={r:k for k,r in enumerate(reps)}
for k,r in enumerate(reps):
    sz=int((lab==r).sum())
    for c in range(2):
        tot[c]+=sz*sum(col(c,r,j)*q(k,c,j) for j in range(N))
num=tot[0]+tot[1]; den=N**4*D**6
val=Fraction(num,den)
claim=Fraction(6805200387067290866396884884379290943985215243,225795045135122559308049147510564660248051712000)
print('red',float(Fraction(tot[0],den)),'blue',float(Fraction(tot[1],den)))
print(val.numerator, val.denominator, float(val)); print('MATCH',val==claim)
print('below record', val<Fraction(27220838459434583306277336063848530765605851167,903180180540490237232196590042258640992206848000))
# transversal
h={r:np.arange(N) for r in reps}; stack=list(reps)
while stack:
    x=stack.pop()
    for p in P:
        y=int(p[x])
        if y not in h: h[y]=p[h[x]]; stack.append(y)
assert len(h)==N
pairs=[tuple(map(int,l.split())) for l in open('pairs.txt')]
pr=np.fromfile('pairs.bin',dtype='<u8').reshape(len(pairs),2,2)
bad=0; nz=0
for t,(i,j) in enumerate(pairs):
    r=int(lab[i]); hx=h[i]; assert hx[r]==i
    jj=int(np.nonzero(hx==j)[0][0])
    for c in range(2):
        d=int(pr[t,c,0])+(int(pr[t,c,1])<<64)
        if d!=q(ridx[r],c,jj) or col(c,i,j)!=col(c,r,jj): bad+=1
        if d*col(c,i,j): nz+=1
print('spot pairs',len(pairs),'mismatches',bad,'nonzero contributions',nz, 'pairs with i not a rep',sum(1 for i,j in pairs if i not in ridx))

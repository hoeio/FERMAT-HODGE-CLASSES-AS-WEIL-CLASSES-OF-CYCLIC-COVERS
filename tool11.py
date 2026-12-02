# Tool 11 (conditional): fivefold characters (7-tuples, level one) that live on a cubic hypersurface in P^6.
# Esnault-Levine-Viehweg: CH_0 = CH_1 = Q for any cubic in P^6, so the character's piece of H^5 comes from H^1 of curves.
# Pairs of atoms of the same Hodge type (curve, uniruled threefold, cubic fivefold) give algebraic classes [a] - [a'].
import sys, itertools, numpy as np
from math import gcd
from exceptional import setup
from dissolve import extras
from sixfold_ref import REF
import fano_lp_n as FL
m=int(sys.argv[1]); U=[t for t in range(1,m) if gcd(t,m)==1]; Uh=[t for t in U if t<=m//2]
K,L,V=setup(m,extras(m)); h=m//2
ref=REF.get(m)
if ref is None:
    for m0 in REF:
        if m%m0==0 and m0 not in (51,) : ref=tuple((m//m0)*x for x in REF[m0]); break
B=np.array([L.piv[c] for c in sorted(L.piv)],dtype=float)             # basis of L (rows)
Pinv=np.linalg.pinv(B)
def coset(D):                 # D: rows = pure differences; returns True where not in L
    C=D@Pinv; res=np.abs(C@B-D).max(axis=1); frac=np.abs(C-np.round(C)).max(axis=1)
    return (frac>0.25),res
T7=np.loadtxt('lev7_%d.txt'%m,dtype=np.int64)
print(m,"level-one 7-tuples:",len(T7),flush=True)
def typekeys(T,base):
    key=np.zeros(len(T),dtype=np.int64)
    for i,t in enumerate(Uh):
        w=((T*t)%m).sum(axis=1)//m-base
        key|=(w.astype(np.int64)<<i)
    return key
k7=typekeys(T7,3)
# vectors V for tuples (vectorised): coordinate x-1 gets +1 for x<=h, coordinate m-x-1 gets -1 for x>h
def Vmat(T):
    M=np.zeros((len(T),h),dtype=np.int64)
    for j in range(T.shape[1]):
        x=T[:,j]; lo=x<=h
        np.add.at(M,(np.nonzero(lo)[0],x[lo]-1),1); np.add.at(M,(np.nonzero(~lo)[0],m-x[~lo]-1),-1)
    if m%2==0: M[:,h-1]%=2
    return M
order=np.argsort(k7,kind='stable'); k7s=k7[order]; T7s=T7[order]
bounds=np.nonzero(np.diff(k7s))[0]+1; starts=np.concatenate([[0],bounds]); ends=np.concatenate([bounds,[len(k7s)]])
print(m,"types of level-one 7-tuples:",len(starts),"| classes with >= 2 members:",int(((ends-starts)>=2).sum()),flush=True)
cand=[]
for s,e in zip(starts,ends):
    if e-s<2: continue
    Vm=Vmat(T7s[s:e]); D=(Vm[1:]-Vm[0]).astype(float)
    out,res=coset(D)
    if res.max()>1e-6: continue
    for i in np.nonzero(out)[0]: cand.append((tuple(T7s[s]),tuple(T7s[s+1+i])))
print(m,"pairs (base, other) of same-type 7-tuples whose difference is outside the lattice:",len(cand),flush=True)
def cubic_certificate(a):
    n=7; cols=[c for c in itertools.product(range(4),repeat=n) if 0<sum(c)<=9 and sum(x*y for x,y in zip(c,a))%m==0]
    cols.sort()
    target=[3]*n; sol=[]
    def dfs(start,rem,chosen):
        if len(chosen)==7:
            if not any(rem):
                E=np.array(chosen,dtype=float).T
                if abs(np.linalg.det(E))>0.5: sol.append(list(chosen)); return True
            return False
        for i in range(start,len(cols)):
            c=cols[i]
            if all(x<=r for x,r in zip(c,rem)):
                if dfs(i,[r-x for x,r in zip(c,rem)],chosen+[c]): return True
        return False
    dfs(0,target,[])
    return sol[0] if sol else None
good=0; shown=0; certs={}
for b0,a7 in cand[:400]:
    for x in (b0,a7):
        if x not in certs: certs[x]=cubic_certificate(x)
    if certs[b0] is not None and certs[a7] is not None:
        good+=1
        if shown<3: shown+=1; print("   BOTH CUBIC:",b0,a7); print("      ",certs[b0]); print("      ",certs[a7])
print(m,"candidate pairs checked:",min(len(cand),400),"| pairs with cubic models for both:",good)
print(m,"7-tuples with a cubic model among those checked:",sum(1 for v in certs.values() if v is not None),"of",len(certs))

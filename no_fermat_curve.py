# Twelfth session: independent check of the statement (section 000.3a) that no Fermat curve carries the elliptic curve with CM by
# Q(sqrt -55): no curve character (c0,c1,c2) mod m has weight 1 exactly on the units t with (-55/t) = +1 (or exactly on the others).
# The original argument was a class-number count; this is brute force for the levels listed.
import numpy as np, sys
from math import gcd
def kron(D,n):
    D%=n; r=1
    while D:
        while D%2==0:
            D//=2
            if n%8 in (3,5): r=-r
        D,n=n,D
        if D%4==3 and n%4==3: r=-r
        D%=n
    return r if n==1 else 0
for m in (55,110,165,220,275,330,385,440):
    U=np.array([t for t in range(1,m) if gcd(t,m)==1])
    k=np.array([kron(-55,int(t)+(55*((int(t)+1)%2) if t%2==0 else 0)) if t%2 else kron(-55,int(t)+55) for t in U])
    target=(k==1)
    c0=np.arange(1,m)[:,None,None]; c1=np.arange(1,m)[None,:,None]; t=U[None,None,:]
    c2=(-c0-c1)%m
    w=((t*c0)%m+(t*c1)%m+(t*c2)%m)//m                       # 1 or 2 where all entries non-zero
    valid=(c2[:,:,0]!=0)
    hit=valid&((w==1)==target[None,None,:]).all(axis=2)
    hit2=valid&((w==2)==target[None,None,:]).all(axis=2)
    print("m =",m,"| curve characters:",int(valid.sum()),"| with the CM type of Q(sqrt -55):",int(hit.sum()+hit2.sum()),flush=True)

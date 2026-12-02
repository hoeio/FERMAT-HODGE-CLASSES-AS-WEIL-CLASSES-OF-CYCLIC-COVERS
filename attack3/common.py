# Independent helpers (referee 3). Exact integer arithmetic only.
from math import gcd
import numpy as np
def units(m): return [t for t in range(1,m) if gcd(t,m)==1]
def weight(a,m,t): 
    assert all((t*x)%m for x in a)
    s=sum((t*x)%m for x in a); assert s%m==0; return s//m
def weights(a,m): return sorted(set(weight(a,m,t) for t in units(m)))
def is_hodge(a,m): return len(a)%2==0 and sum(a)%m==0 and all(x%m for x in a) and weights(a,m)==[len(a)//2]
def order(u,m):
    k=1;y=u%m
    while y!=1: y=y*u%m;k+=1
    return k
def gvec(a,m):
    """class of the multiset a in G_m = Z[Z/m - 0]/([x]+[-x]); coordinates 1..floor(m/2); for even m the last coordinate is mod 2
    (handled by putting 2*e_{m/2} in every lattice)."""
    h=m//2; v=[0]*h
    for x in a:
        x%=m; assert x
        if x<=h: v[x-1]+=1
        else: v[m-x-1]-=1
    if m%2==0: v[h-1]%=2
    return v
def xgcd(a,b):
    if b==0: return (abs(a),(1 if a>=0 else -1),0)
    g,x,y=xgcd(b,a%b); return g,y,x-(a//b)*y
class Lat:
    def __init__(s,n,m=None):
        s.n=n; s.piv={}
        if m is not None and m%2==0:
            e=[0]*n; e[m//2-1]=2; s.add(e)
    def add(s,v):
        v=list(v)
        for c in range(s.n):
            if v[c]==0: continue
            if c not in s.piv:
                if v[c]<0: v=[-x for x in v]
                s.piv[c]=v; return True
            r=s.piv[c]
            if v[c]%r[c]==0:
                q=v[c]//r[c]; v=[x-q*y for x,y in zip(v,r)]
            else:
                g,x,y=xgcd(r[c],v[c]); a1,b1=r[c]//g,v[c]//g
                nr=[x*p+y*q for p,q in zip(r,v)]; v=[a1*q-b1*p for p,q in zip(r,v)]
                s.piv[c]=nr
        return False
    def contains(s,v):
        v=list(v)
        for c in range(s.n):
            if v[c]==0: continue
            if c not in s.piv or v[c]%s.piv[c][c]: return False
            q=v[c]//s.piv[c][c]; r=s.piv[c]; v=[x-q*y for x,y in zip(v,r)]
        return True
def surface_hodge(m):
    """all Hodge 4-tuples a<=b<=c (d determined) of degree m, not of the form (x,-x,y,-y)"""
    U=np.array(units(m)); out=[]
    for a in range(1,m):
        b=np.arange(a,m)[:,None]; c=np.arange(1,m)[None,:]
        d=(-(a+b+c))%m
        ok=(c>=b)&(d!=0)
        w=np.zeros(ok.shape,dtype=np.int64); good=ok.copy()
        for t in U:
            s=(t*a)%m+(t*b)%m+(t*c)%m+(t*d)%m
            good&=(s==2*m)
        bb,cc=np.nonzero(good)
        for i,j in zip(bb,cc):
            B=a+i; C=1+j; D=int(d[i,j])
            t4=(a,int(B),int(C),D)
            out.append(t4)
    return out
def std_lattice(m,hd=True):
    n=m//2; L=Lat(n,m)
    for b in surface_hodge(m):
        v=gvec(b,m)
        if any(v): L.add(v)
    if hd:
        ps=[p for p in range(3,m+1) if m%p==0 and all(p%q for q in range(2,p))]
        for p in ps:
            for x in range(1,m):
                blk=[(x+k*m//p)%m for k in range(p)]+[(-p*x)%m]
                if 0 not in blk: L.add(gvec(blk,m))
    return L

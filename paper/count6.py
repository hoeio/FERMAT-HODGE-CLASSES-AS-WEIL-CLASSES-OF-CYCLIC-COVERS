#!/usr/bin/env python3
# Stage 1 for the xi_68 carrier: point-count histograms over F_p, F_{p^2}, F_{p^3}, saved to paper/out/hist6_<p>.json.
import sys, subprocess, json, time
from math import gcd
import numpy as np, sympy as sp
def order(u,m):
    k=1;y=u
    while y!=1: y=y*u%m;k+=1
    return k
m=204; a=(1,13,53,77,157,161,169,185); p=int(sys.argv[1]); procs=12; t0=time.time()
U=[t for t in range(1,m) if gcd(t,m)==1]; H=[u for u in U if sorted((u*y)%m for y in a)==sorted(a)]
g=[h for h in H if order(h,m)==len(H)][0]; N=len(H); assert (m-1) not in H and N==len(a) and (p-1)%m==0 and (p-1)%N==0 and p%3==1
orb=[pow(g,k,m) for k in range(N)]; assert sorted(orb)==sorted(a) and sum(orb)%m==0
gp=next(w for w in range(2,p) if all(pow(w,(p-1)//q,p)!=1 for q in sp.primefactors(p-1)))
ind=np.zeros(p,dtype=np.int64); y=1
for k in range(p-1): ind[y]=k; y=y*gp%p
zN=pow(gp,(p-1)//N,p); pts=[pow(zN,k,p) for k in range(N)]
ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
for pj,bj in zip(pts,orb):
    v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj)%m
h1=np.bincount(e[ok],minlength=m); h1[0]+=1
d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1); h2=np.zeros(m,dtype=np.int64)
for X0 in range(0,p,512):
    X,Y=np.meshgrid(np.arange(X0,min(p,X0+512)),np.arange(p),indexing='ij'); e2=np.zeros(X.shape,dtype=np.int64); ok2=np.ones(X.shape,dtype=bool)
    for pj,bj in zip(pts,orb):
        v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj)%m
    h2+=np.bincount(e2[ok2],minlength=m)
h2[0]+=1
s=next(s for s in range(2,p) if pow(s,(p-1)//3,p)!=1)
cuts=[p*i//procs for i in range(procs+1)]
jobs=[subprocess.Popen(["paper/count3",str(p),str(m),str(s),str(N)]+[str(c) for c in pts]+[str(b) for b in orb]+[str(gp),str(cuts[i]),str(cuts[i+1])],stdout=subprocess.PIPE,text=True) for i in range(procs)]
h3=[0]*m
for j in jobs:
    out=j.communicate()[0].split(); assert len(out)==m and j.returncode==0
    h3=[x+int(v) for x,v in zip(h3,out)]
h3[0]+=1; assert sum(h3)==p**3+1-N and int(h2.sum())==p*p+1-N and int(h1.sum())==p+1-N
json.dump(dict(m=m,a=a,p=p,H=H,orb=orb,pts=pts,g=gp,h1=[int(v) for v in h1],h2=[int(v) for v in h2],h3=h3),open("paper/out/hist6_%d.json"%p,"w"))
print("saved paper/out/hist6_%d.json in %.0f s"%(p,time.time()-t0))

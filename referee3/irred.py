# Is the characteristic polynomial P_p of Frobenius on the rank-4 K-eigenpart irreducible over K?
# If A' had CM, P_p would be reducible over K for every p, or generate one fixed quartic extension L'/K.
import numpy as np, itertools
from math import gcd
src=open("weil_genuine.py").read(); src=src[:src.index("    out=[]\n    for t in")]
src+='''
    reps=[]; seen=set()
    for t in U:
        cos=frozenset((t*h)%m for h in H)
        if cos in seen: continue
        seen.add(cos); reps.append(t)
    res=[]
    for t in reps:
        e1=-S1(t)
        X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
        for pj,bj in zip(pts,ex):
            v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*((t*bj)%m)*c)%(p-1)
        S2=np.exp(2j*np.pi*e2[ok2]/(p-1)).sum()+(1 if sum(ex)%m==0 else 0)
        e2s=(e1*e1+S2)/2; e4=p*p*e2s/np.conj(e2s); e3=e4*np.conj(e1)/p
        res.append(np.roots([1,-e1,e2s,-e3,e4]))
    return res
'''
ns={}; exec(src,ns)
def isint(vals,tol=1e-5):
    c=np.poly(vals); return np.abs(c-np.round(c.real)).max()<tol*max(1,np.abs(c).max()**0.5)
for m,a,ps in ((33,(1,4,16,25,31,22),(331,661,991)),(66,(1,25,31,37,49,55),(331,661,991)),(84,(1,25,37,43,67,79),(337,421,673)),(39,(1,14,16,22,29,35),(79,157,313)),(25,(1,6,11,16,21,20),(101,151)),(48,(1,13,25,37,24,44),(97,193))):
    for p in ps:
        R=ns['run'](m,a,p); assert len(R)==4
        lin=sum(isint([R[k][i[k]] for k in range(4)]) for i in itertools.product(range(4),repeat=4))
        prs=list(itertools.combinations(range(4),2))
        quad=sum(isint([R[k][i[k][0]]+R[k][i[k][1]] for k in range(4)]) and isint([R[k][i[k][0]]*R[k][i[k][1]] for k in range(4)]) for i in itertools.product(prs,repeat=4))
        # sanity: trace itself is in O_K
        tr=isint([R[k].sum() for k in range(4)])
        print(m,p,"trace in O_K:",tr,"| K-rational roots:",lin,"| quadratic factors over K:",quad, "=> irreducible over K" if tr and lin==0 and quad==0 else "")
print("--- ratios alpha_i/alpha_j: smallest distance of arg/(2 pi) to a rational with denominator <= 600")
from fractions import Fraction
for m,a,ps in ((33,(1,4,16,25,31,22),(331,661,991)),(66,(1,25,31,37,49,55),(331,661,991)),(84,(1,25,37,43,67,79),(337,421,673)),(39,(1,14,16,22,29,35),(79,157,313))):
    for p in ps:
        R=ns['run'](m,a,p); best=1
        for r in R:
            for i,j in itertools.combinations(range(4),2):
                x=(np.angle(r[i]/r[j])/(2*np.pi))%1
                for q in range(1,601):
                    best=min(best,abs(x*q-round(x*q))/q*q)   # distance of q*x to an integer
        print(m,p,"min over q<=600 of dist(q*arg/2pi, Z):","%.2e"%best)

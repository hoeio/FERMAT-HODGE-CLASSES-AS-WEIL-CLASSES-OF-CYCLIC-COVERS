# CM atoms for any CM subfield F of Q(zeta_m): H = Gal(Q(zeta_m)/F) (a subgroup of units not containing -1),
# Phi a CM type of F.  Atom: integer x in G_m with weight function k*(1_Phi - 1/2), k minimal.
# For t in H the element x - t.x is pure; is it in the lattice of known classes?  If not, the exceptional
# class of degree m is a "gluing" for F: it identifies the Hodge structure of type Phi with its translate by t.
import sys, itertools
from math import gcd
from index_check import int_kernel
from exceptional import setup
from dissolve import extras
m=int(sys.argv[1]); maxdeg=int(sys.argv[2]) if len(sys.argv)>2 else 8
h=m//2; U=[t for t in range(1,m) if gcd(t,m)==1]; Uh=[t for t in range(1,h+1) if gcd(t,m)==1]
K,L,V=setup(m,extras(m))
rows=[[2*(t*x%m)-m for t in Uh] for x in range(1,h+1)]
def gen(S):
    H={1}
    while True:
        N={a*b%m for a in H for b in S}|H
        if N==H: return frozenset(H)
        H=N
subs={gen([])}
for a in U: subs.add(gen([a]))
for a,b in itertools.combinations(U,2): subs.add(gen([a,b]))
if len(U)<=48:
    for S in itertools.combinations(U,3): subs.add(gen(S))
subs=[H for H in subs if (m-1) not in H and 2<=len(U)//len(H)<=maxdeg]
def act(t,x):
    y=[0]*h
    for i,c in enumerate(x):
        if not c: continue
        j=t*(i+1)%m
        if j<=h: y[j-1]+=c
        else: y[m-j-1]-=c
    if m%2==0: y[h-1]%=2
    return y
def solve(T):
    ker=int_kernel(rows+[T]); cur=None
    for k in ker:
        if k[-1]==0: continue
        if cur is None: cur=list(k); continue
        a,b=cur[-1],k[-1]; x0,y0,x1,y1=1,0,0,1; aa,bb=a,b
        while bb: q=aa//bb; aa,bb=bb,aa-q*bb; x0,x1=x1,x0-q*x1; y0,y1=y1,y0-q*y1
        cur=[x0*u+y0*v for u,v in zip(cur,k)]
    if cur is None: return None,None
    if cur[-1]<0: cur=[-u for u in cur]
    x=[-u for u in cur[:-1]]
    if m%2==0: x[h-1]%=2
    return x,cur[-1]
print(m,"CM subfields of degree <=",maxdeg,":",len(subs),flush=True)
hits=0
for H in sorted(subs,key=lambda H:-len(H)):
    cosets=[]; seen=set()
    for t in U:
        if t in seen: continue
        c=frozenset(t*s%m for s in H); seen|=c; cosets.append(c)
    pairs=[]; done=set()
    for c in cosets:
        if c in done: continue
        cb=frozenset((m-t)%m for t in c); done|={c,cb}; pairs.append((c,cb))
    n=len(pairs); atoms=[]
    for bits in itertools.product((0,1),repeat=n-1):
        Phi=set(pairs[0][0])
        for (c,cb),bt in zip(pairs[1:],bits): Phi|=(cb if bt else c)
        T=[m*(1 if t in Phi else -1) for t in Uh]
        x,k=solve(T)
        if x is not None: atoms.append((x,k,[k*v for v in T]))
    if len(atoms)<2: continue
    rel=int_kernel([a[2] for a in atoms])        # integer relations among the weight functions
    out=0
    for r in rel:
        v=[sum(c*a[0][j] for c,a in zip(r,atoms)) for j in range(h)]
        if m%2==0: v[h-1]%=2
        if not L.contains(v): out+=1
    if out:
        hits+=1; print(m,"field degree",2*n,"| H order",len(H),sorted(H)[:4],"| CM types",len(atoms),"weights",sorted({a[1] for a in atoms}),"| relations among CM types:",len(rel),"outside the lattice:",out,flush=True)
print(m,"fields with a CM-type relation outside the lattice:",hits)

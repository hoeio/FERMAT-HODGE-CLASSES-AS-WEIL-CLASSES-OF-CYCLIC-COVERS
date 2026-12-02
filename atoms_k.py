# Elliptic atoms.  For an odd quadratic character chi of (Z/m)^* (an imaginary quadratic field K in Q(zeta_m)),
# an "atom" is an integer element x of G_m whose weight function is (const) - chi/2: the Hodge structure of an
# elliptic curve with CM by K.  If one exists, t -> class of (x - t.x) [chi(t)=1] or (x + t.x) [chi(t)=-1] in H/L
# is a homomorphism phi_K.  Non-trivial phi_K means: the exceptional class of degree m is the gluing of the two
# "halves" of that elliptic curve, as for E55 (K=Q(sqrt-55), halves split by sqrt5).
import sys, itertools, ast, re
from math import gcd
from collections import defaultdict
from lattice_check import Lattice, vec
from index_check import int_kernel
from exceptional import setup
def quad_chars(m):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    sq={t*t%m for t in U}; reps=[]; span={1}
    for t in U:                       # generators of U / U^2
        if t not in {s*q%m for s in span for q in sq}:
            reps.append(t); span|={s*t%m for s in span}
    coset=lambda t: next(s for s in span if (t*pow(s,-1,m))%m in sq)
    # express coset rep as product of generators
    expo={1:()}
    for r in reps:
        for s,e in list(expo.items()): expo[s*r%m]=e+(r,)
    out=[]
    for signs in itertools.product((1,-1),repeat=len(reps)):
        sg=dict(zip(reps,signs))
        chi={t: __import__('math').prod(sg[r] for r in expo[coset(t)]) for t in U}
        out.append(chi)
    return U,out
def name(chi,U,m):
    for D in range(1,4*m+1):
        for s in (-1,1):
            d=s*D
            try:
                from sympy import jacobi_symbol
                ok=True
                for t in U:
                    tt=t
                    while tt%2==0: tt+=m      # odd representative (m odd) -- else skip even
                    if gcd(tt,2*D)!=1: ok=False; break
                    if jacobi_symbol(d%tt,tt)!=chi[t]: ok=False; break
                if ok: return d
            except Exception: pass
    return None
def run(m,extra):
    h=m//2; K,L,V=setup(m,extra)
    if 'blocks' in sys.argv:
        from index_check import primes as _pr
        L=Lattice(h)
        if m%2==0: e=[0]*h; e[h-1]=1; L.add(e)
        for p in _pr(m):
            for x in range(1,m):
                blk=[(x+k*m//p)%m for k in range(p)]+[(-p*x)%m]
                if 0 not in blk: L.add(V(blk))
    U,chars=quad_chars(m)
    Uh=[t for t in range(1,h+1) if gcd(t,m)==1]
    rows=[[2*(t*x%m)-m for t in Uh] for x in range(1,h+1)]
    res=[]
    for chi in chars:
        if chi[m-1]!=-1: continue
        T=[m*chi[t] for t in Uh]
        ker=int_kernel(rows+[T])
        g=0
        for k in ker: g=gcd(g,abs(k[-1]))
        # combine kernel vectors to get last coordinate 1 (extended gcd)
        cur=None
        for k in ker:
            if k[-1]==0: continue
            if cur is None: cur=list(k); continue
            a,b=cur[-1],k[-1]
            # ext gcd
            x0,y0,x1,y1=1,0,0,1; aa,bb=a,b
            while bb: q=aa//bb; aa,bb=bb,aa-q*bb; x0,x1=x1,x0-q*x1; y0,y1=y1,y0-q*y1
            cur=[x0*u+y0*v for u,v in zip(cur,k)]
        if cur[-1]<0: cur=[-u for u in cur]
        x=[-u for u in cur[:-1]]          # sum x_i r_i = T  => weights = chi/2*... (sign irrelevant)
        if m%2==0: x[h-1]%=2
        def act(t,x):
            y=[0]*h
            for i,c in enumerate(x):
                if not c: continue
                j=t*(i+1)%m
                if j<=h: y[j-1]+=c
                else: y[m-j-1]-=c
            if m%2==0: y[h-1]%=2
            return y
        phi={}
        for t in U:
            y=act(t,x); v=[a-b for a,b in zip(x,y)] if chi[t]==1 else [a+b for a,b in zip(x,y)]
            phi[t]=0 if L.contains(v) else 1
        res.append((chi,phi,g))
    return U,chars,res
if __name__=="__main__":
    openset=defaultdict(set)
    for l in open('orbits3.txt'):
        if ' OPEN' in l:
            mm=int(l.split()[0]); a=ast.literal_eval(re.search(r'\(.*?\)',l).group())
            openset[mm]|={tuple(sorted(t*x%mm for x in a)) for t in range(1,mm) if gcd(t,mm)==1}
    nop=defaultdict(list)
    for fn in ('nopair.txt',):
        for l in open(fn):
            v=tuple(map(int,l.split())); nop[v[0]].append(v[1:7])
    for m in map(int,[a for a in sys.argv[1:] if a not in ('std','blocks')]):
        from dissolve import extras as _ex
        extra=_ex(m) if 'std' not in sys.argv else []
        U,chars,res=run(m,extra)
        for chi,phi,g in res:
            D=name(chi,U,m)
            nz=[t for t in U if phi[t]]
            if not nz: print(m,"K: disc",D,"atom of weight k =",g,"; phi trivial (all gluings in lattice)"); continue
            # identify phi as a quadratic character eta: phi(t)=1 iff eta(t)=-1
            eta=[k for k,c in enumerate(chars) if all((c[t]==-1)==(phi[t]==1) for t in U)]
            De=name(chars[eta[0]],U,m) if eta else None
            print(m,"K: disc",D,"atom of weight k =",g,"; phi NON-trivial on",len(nz),"of",len(U),"units; phi is a quadratic character:",bool(eta),"disc",De)

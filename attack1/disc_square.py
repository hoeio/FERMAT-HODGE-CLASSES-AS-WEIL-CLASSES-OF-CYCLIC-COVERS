# attack1 round 2: CORRECT squareness test.  disc(P_p) lies in K^+ and has constant sign (totally negative for (a) at p=661, 991; handled by the -3 branch) (see disc_probe.py),
# so x = disc_p*disc_q is a square in the CM field K iff it is a square in K^+ (a totally positive x cannot be beta*z^2 with
# beta totally negative).  x in O_{K^+}, K^+ real quadratic, conjugates x1 != x2 > 0:  x square in K^+ iff
# sqrt(x1 x2) in Z and sqrt(x1)+sqrt(x2) or sqrt(x1)-sqrt(x2) in Z.   Positive control: x = disc_p^2.
import pickle, itertools, mpmath as mp
mp.mp.dps=300
D=pickle.load(open('attack1/discs.pkl','rb'))
def conj2(key):
    v=[mp.mpf(r) for r,i in D[key]]; assert all(abs(mp.mpf(i))<mp.mpf(10)**-200 for r,i in D[key])
    a=v[0]; b=next(x for x in v if abs(x-a)>1); assert all(min(abs(x-a),abs(x-b))<mp.mpf(10)**-200 for x in v)
    # conjugate pairing must be consistent across primes: return in embedding order (value at rep 0, value at the first rep where it differs is NOT canonical) -> return full vector
    return v
def nearint(x): return abs(x-mp.nint(x))<mp.mpf(10)**-150
def sq_Kplus(v):   # v: 4 real values (two distinct, each twice)
    a=v[0]; b=next(x for x in v if abs(x-a)>mp.mpf(10)**-100)
    assert a*b>0
    if a<0: a,b=-3*a,-3*b      # totally negative: x square in K=K^+(sqrt -3) iff -3x square in K^+  (cases a,b,c only)
    return nearint(mp.sqrt(a*b)) and (nearint(mp.sqrt(a)+mp.sqrt(b)) or nearint(mp.sqrt(a)-mp.sqrt(b)))
names=sorted({k[0] for k in D})
for nm in names:
    ps=sorted(p for (n,p) in D if n==nm); V={p:conj2((nm,p)) for p in ps}
    print(nm,'| control disc_p^2:',[sq_Kplus([x*x for x in V[p]]) for p in ps],'| disc_p square in K:',[sq_Kplus(V[p]) for p in ps],
          '| disc_p*disc_q square in K:',[(p,q,sq_Kplus([x*y for x,y in zip(V[p],V[q])])) for p,q in itertools.combinations(ps,2)])

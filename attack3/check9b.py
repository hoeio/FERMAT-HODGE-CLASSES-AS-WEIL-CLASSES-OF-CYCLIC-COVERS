# Round 6: why does my G differ from end_exact's for (c), p=421?  The two scripts use different generators of H for the labelling of the
# points (mine u=79, end_exact the first generator in increasing order, 67 = 79^-1), i.e. different primes above p of the field of definition.
import sys; sys.path.insert(0,'attack3'); sys.path.insert(0,'paper')
import sympy as sp, mpmath as mp
import check9_lib as C9, end_exact as EE
x=sp.symbols('x')
for name,m,a,p,us,fx in (("(c)",84,(1,79,25,43,37,67),421,(79,67),[]),("(c)",84,(1,79,25,43,37,67),337,(79,67),[]),("(c)",84,(1,79,25,43,37,67),673,(79,67),[]),
                         ("(a)",33,(1,4,16,31,25,22),331,(4,16,31,25),[22]),("(d)",39,(1,29,22,14,16,35),79,(29,35),[])):
    G,nr,H=EE.frobenius(m,a,p); theirs=[int(c) for c in G.all_coeffs()]
    for u in us:
        co,roots,e4s,orb=C9.myG(m,u,fx,p); P=sp.Poly(co,x,domain='ZZ')
        l,B=EE.no_root_of_unity_ratio(P) if P.is_irreducible else (None,None)
        mine=C9.my_rou_cert(co); mine2=C9.my_rou_cert(co,l=998244353)
        print("%s p=%d labelling generator %d: equals end_exact G: %s | irreducible over Q (sympy): %s | end_exact's certificate on it: l=%s | my certificate mod 10^9+7: %s, mod 998244353: %s | 10^9+7 divides disc(G): %s"%(
            name,p,u,co==theirs,P.is_irreducible,l,mine[0],mine2[0],sp.gcd(sp.Poly(co,x,modulus=10**9+7),sp.Poly(co,x,modulus=10**9+7).diff(x)).degree()>0),flush=True)

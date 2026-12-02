# attack1 round 2: redo the discriminant-squareness test at 300 digits, with a positive control (disc_p^2) at the same size.
import io, contextlib, itertools
src=open('attack3/check4.py').read().replace('mp.mp.dps=60','mp.mp.dps=300')
with contextlib.redirect_stdout(io.StringIO()):
    ns={'__name__':'chk'}; exec(src,ns)
mp=ns['mp']; discs=ns['discs']; sq=ns['is_square_in_K']
names=sorted({k[0] for k in discs})
for nm in names:
    ps=sorted(p for (n,p) in discs if n==nm)
    print(nm,'control disc_p^2 square:',[sq([x*x for x in discs[(nm,p)]]) for p in ps],
          '| disc_p square:',[sq(discs[(nm,p)]) for p in ps],
          '| disc_p*disc_q square:',[(p,q,sq([x*y for x,y in zip(discs[(nm,p)],discs[(nm,q)])])) for p,q in itertools.combinations(ps,2)])

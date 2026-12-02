# attack1 round 2: is attack3/check4.is_square_in_K able to return True at the size of disc_p*disc_q ?
# positive control: x = disc_p^2 (a square in K by construction), same magnitude as disc_p*disc_q.
import sys, io, contextlib, itertools
src=open('attack3/check4.py').read()
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    ns={'__name__':'chk'}; exec(src,ns)
mp=ns['mp']; print('mp.dps =',mp.mp.dps if hasattr(mp,'mp') else mp.dps)
discs=ns['discs']; sq=ns['is_square_in_K']
for key in sorted(discs):
    d=discs[key]
    mag=max(abs(x) for x in d)
    print(key,'|disc|~%.1e'%float(mag),'disc^2 recognised as square:',sq([x*x for x in d]), '| p^12-size control (disc*conj-perm of itself is not used)')

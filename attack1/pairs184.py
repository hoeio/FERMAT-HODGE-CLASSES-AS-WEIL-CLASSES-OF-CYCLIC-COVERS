# attack1 round 2: of the 184 multisets of Prop count(a), how many contain a genuine pair (x,-x), x != -x ?
import io, contextlib, collections
src=open('paper/congruent184.py').read().split("# variants a reader might mean")[0]
with contextlib.redirect_stdout(io.StringIO()):
    ns={'__name__':'c'}; exec(src,ns)
out=ns['out']; m=110
gen=[a for h,a in out if any((m-x) in a and 2*x!=m for x in a)]
print(len(out),'genuine pair:',len(gen),'| contain 55:',sum(55 in a for h,a in out),'| by length (genuine pair):',collections.Counter(len(a) for a in gen),'| by length (none):',collections.Counter(len(a) for h,a in out if a not in gen))

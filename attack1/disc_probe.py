# attack1 round 2: where does disc(P_p) live?  (300 digits)
import io, contextlib, itertools
src=open('attack3/check4.py').read().replace('mp.mp.dps=60','mp.mp.dps=300')
src=src.replace("        discs[(name,p)]=","        EE=globals().setdefault('EE',{}); EE[(name,p)]=(E,reps)\n        discs[(name,p)]=")
with contextlib.redirect_stdout(io.StringIO()):
    ns={'__name__':'chk'}; exec(src,ns)
mp=ns['mp']; discs=ns['discs']; EE=ns['EE']
import pickle
out={}
for key in sorted(discs):
    d=discs[key]; E,reps=EE[key]; p=key[1]
    u=[e[3]/p**2 for e in E]
    print(key,'reps',reps)
    print('   e4/p^2 :',[mp.nstr(x,8) for x in u],' order of root of unity:',[next((q for q in range(1,700) if abs(x**q-1)<mp.mpf(10)**-100),None) for x in u])
    print('   disc   :',[mp.nstr(x,25) for x in d])
    out[key]=[(str(x.real),str(x.imag)) for x in d]
pickle.dump(out,open('attack1/discs.pkl','wb'))

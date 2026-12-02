# attack1 round 2: Galois structure of P_p over K at 300 digits: disc square?  resolvent cubic roots in K?  pair relation a1*a4=a2*a3 ?
import io, contextlib, itertools
src=open('attack3/check4.py').read().replace('mp.mp.dps=60','mp.mp.dps=300')
src=src.replace("        discs[(name,p)]=","        ROOTS=globals().setdefault('ROOTS',{}); ROOTS[(name,p)]=(R,E)\n        discs[(name,p)]=")
with contextlib.redirect_stdout(io.StringIO()):
    ns={'__name__':'chk'}; exec(src,ns)
mp=ns['mp']; isint=ns['isint']; ROOTS=ns['ROOTS']
for key in sorted(ROOTS):
    R,E=ROOTS[key]; p=key[1]
    # resolvent cubic roots per embedding
    th=[[r[0]*r[1]+r[2]*r[3], r[0]*r[2]+r[1]*r[3], r[0]*r[3]+r[1]*r[2]] for r in R]
    inK=sum(isint([th[k][i[k]] for k in range(4)]) for i in itertools.product(range(3),repeat=4))
    # sqrt(e4) = pair product ?
    pr=min(abs(r[i]*r[j]-r[k]*r[l])/p for r in R for (i,j,k,l) in ((0,1,2,3),(0,2,1,3),(0,3,1,2)))
    D=[mp.fprod(r[i]-r[j] for i,j in itertools.combinations(range(4),2)) for r in R]
    dsq=any(isint([e*v for e,v in zip(sg,D)]) for sg in itertools.product((1,-1),repeat=4))
    distinct=min(abs(D[i]**2-D[j]**2) for i,j in itertools.combinations(range(4),2))
    print(key,'sqrt(disc) in O_K:',dsq,'| conj of disc distinct (min gap %.1e)'%float(distinct),'| resolvent-cubic roots in K (choices):',inK,'| min |a_i a_j - a_k a_l|/p = %.2e'%float(pr))

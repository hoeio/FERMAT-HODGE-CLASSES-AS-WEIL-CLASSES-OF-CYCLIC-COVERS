# Among the Fano-model hits in degree M, which are equivalent (modulo classically algebraic blocks)
# to the pull-back of a given open class?
import sys, re, ast
from exceptional import setup
M=int(sys.argv[1]); ref=tuple(map(int,sys.argv[2:8])); k=int(sys.argv[8])
hits=[ast.literal_eval(re.search(r'FANO (\(.*?\))',l).group(1)) for l in open(f'lp{M}.log') if 'FANO' in l]
expl=[tuple(map(int,l.split()))[1:7] for l in open(f'dlp{M}/nopair.txt') if l.split()[7]!='0']
K,L,V=setup(M,expl)
vr=V([k*x for x in ref])
print("degree",M,"reference in lattice of classical blocks:",L.contains(vr),flush=True)
for b in hits:
    vb=V(b)
    print("  ",b,"| in lattice:",L.contains(vb),"| EQUIVALENT TO REFERENCE:",L.contains([x-y for x,y in zip(vb,vr)]),flush=True)

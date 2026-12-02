# Does E55 = [b]+[3b] dissolve into standard relations (Hodge 4-tuples, standard blocks) in degree 55k?
import sys
from exceptional import setup
k=int(sys.argv[1]); m=55*k; b=(1,16,26,31,36)
K,L,V=setup(m)
el=[k*x%m for x in b]+[k*3*x%m for x in b]
print("E55 pulled back to degree",m,": in the standard lattice:",L.contains(V(el)),flush=True)

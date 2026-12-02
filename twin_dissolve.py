# Does the degree-39 gluing class [b]+[7b], b=(1,16,22), become a combination of standard relations
# (Hodge 4-tuples and standard blocks only) after pull-back to degree 39k?  Same question for E55 = [b]+[3b] in degree 55k.
import sys
from exceptional import setup
for m0,b,t,ks in ((39,(1,16,22),7,(1,2,3)),(55,(1,16,26,31,36),3,(1,2,3))):
    for k in ks:
        m=m0*k; K,L,V=setup(m)
        el=[k*x%m for x in b]+[k*t*x%m for x in b]
        print("degree",m0,"class pulled back to",m,": in the standard lattice:",L.contains(V(el)),flush=True)

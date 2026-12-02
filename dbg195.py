from exceptional import setup
from math import gcd
for m,els in ((39,[[(1,16,22),(7,34,37)]]),(15,[[(1,2,12),(3,13,14)]]),(195,[[(5,80,110),(35,170,185)],[(13,26,156),(39,169,182)]])):
    K,L,V=setup(m); U=[t for t in range(1,m) if gcd(t,m)==1]
    for el in els:
        a=[x for b in el for x in b]
        print(m,a,"weights",{sum(t*x%m for x in a)//m for t in U},"in L:",L.contains(V(a)))

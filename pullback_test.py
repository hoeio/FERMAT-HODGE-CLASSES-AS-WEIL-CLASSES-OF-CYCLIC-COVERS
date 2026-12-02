# Does an exceptional class become an integer combination of Lefschetz blocks and standard blocks
# after pulling back to a multiple of its degree?  (It does for degree 33 -> 66.)
import sys
from exceptional import setup
E={35:(1,3,8,16,23,28,30,31),55:(2,6,7,17,21,32,41,46,51,52),57:(1,7,13,22,28,34,40,43,46,51),33:(1,4,16,22,25,31)}
m0=int(sys.argv[1])
for k in map(int,sys.argv[2:]):
    m=m0*k; K,L,V=setup(m)
    print(m0,"x",k,"=",m,": pull-back in <Hodge 4-tuples, standard blocks>:",L.contains(V([k*x for x in E[m0]])),flush=True)

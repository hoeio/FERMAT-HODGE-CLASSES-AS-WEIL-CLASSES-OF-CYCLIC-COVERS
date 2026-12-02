# products alpha_i*alpha_j/p against ALL roots of unity of order <= 120 (paper only states order | 24m)
import numpy as np, itertools
exec(open('referee3/irred.py').read().split("def isint")[0])
for m,a,ps in ((33,(1,4,16,25,31,22),(331,661,991)),(66,(1,25,31,37,49,55),(331,661,991)),(84,(1,25,37,43,67,79),(337,421,673)),(39,(1,14,16,22,29,35),(79,157,313))):
    for p in ps:
        R=ns['run'](m,a,p); best=(1,0)
        for r in R:
            assert np.abs(np.abs(r)/p**.5-1).max()<1e-8
            for i,j in itertools.combinations(range(4),2):
                x=(np.angle(r[i]*r[j]/p)/(2*np.pi))%1
                for q in range(1,121):
                    d=abs(x*q-round(x*q))
                    if d<best[0]: best=(d,q)
        print(m,p,"min dist %.2e at order %d"%best)

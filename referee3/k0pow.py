# Structure (3) after base change: would force {alpha^k} at embedding tau to coincide with that at g.tau for some k,
# i.e. some ratio alpha_i(tau)/alpha_j(tau') to be a root of unity for tau' = g tau (tau' != tau).
import numpy as np, itertools
exec(open('referee3/irred.py').read().split("def isint")[0])
for m,a,ps in ((33,(1,4,16,25,31,22),(331,661,991)),(66,(1,25,31,37,49,55),(331,661,991)),(84,(1,25,37,43,67,79),(337,421,673))):
    for p in ps:
        R=ns['run'](m,a,p); out=[]
        for k in range(1,4):
            best=min(abs(x*q-round(x*q)) for i in range(4) for j in range(4) for q in range(1,601) for x in [(np.angle(R[0][i]/R[k][j])/(2*np.pi))%1])
            out.append("%.1e"%best)
        print(m,p,"embedding 0 against embeddings 1,2,3: min dist(q*arg/2pi,Z), q<=600:",out)

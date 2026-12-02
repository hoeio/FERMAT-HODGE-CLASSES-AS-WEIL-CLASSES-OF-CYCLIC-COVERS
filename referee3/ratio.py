import numpy as np, itertools
exec(open('referee3/irred.py').read().split("def isint")[0])
for m,a,p in ((33,(1,4,16,25,31,22),331),(66,(1,25,31,37,49,55),331)):
    R=ns['run'](m,a,p); L=[]
    for k,r in enumerate(R):
        for i,j in itertools.combinations(range(4),2):
            x=(np.angle(r[i]/r[j])/(2*np.pi))%1
            for q in range(1,601):
                L.append((abs(x*q-round(x*q)),q,k,i,j,x))
    L.sort(); print(m,p,L[:4])

import numpy as np, mpmath as mp
from twisted_form import form
for m,a,t in ((110,(1,31,71,81,91,55),91),(55,(1,26,16,31,36),13),(69,(1,4,13,16,25,31,49,52,55,58,64,46),4)):
    A,c=form(a[:-1],m,t)
    print(m,t,"exponents",[(t*x)%m for x in a])
    print(" numpy det:",np.linalg.det(A)," mpmath det:",mp.det(mp.matrix(A.tolist())),
          " predicted |det|:",abs(1-1/np.prod(c))/np.prod([abs(1-x) for x in c]))
    print(" diag:",np.round(np.diag(A),4))

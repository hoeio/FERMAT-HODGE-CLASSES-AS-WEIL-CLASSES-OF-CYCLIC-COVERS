# which (case, unit) in twisted_form.py give nan/zero det (the check there passes silently on nan)
import numpy as np, warnings
from math import gcd
from twisted_form import form
warnings.simplefilter("error")
for name,m,a in (("E55",110,(1,31,71,81,91,55)),("degree 33",33,(1,31,4,25,16,22)),("E68",204,(1,13,53,77,157,161,169,185)),
                 ("E55 threefold piece",55,(1,26,16,31,36)),("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46))):
    bad=[]
    for t in range(1,m):
        if gcd(t,m)!=1: continue
        A,c=form(a[:-1],m,t)
        try:
            d=np.linalg.det(A)
            if not np.isfinite(d): bad.append((t,d))
        except Exception as e: bad.append((t,str(e)[:40]))
    print(name,"bad units:",len(bad),bad[:3])

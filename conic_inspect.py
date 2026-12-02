import numpy as np
E=np.load('conic_examples.npy')
F=lambda u: sum(u[j]**3*u[(j+1)%5]**2 for j in range(5))
for x in E:
    M=x.reshape(3,5); 
    if (np.abs(M).max(axis=0)<1e-6).any(): continue
    if np.linalg.matrix_rank(M,tol=1e-6)<3: continue
    # roots of each coordinate quadratic
    roots=[np.roots([M[2,j],M[1,j],M[0,j]]) for j in range(5)]
    allr=np.concatenate(roots)
    # common root of all five?
    common=[r for r in roots[0] if all(np.abs(rr-r).min()<1e-5 for rr in roots[1:])]
    # multiplicity pattern: how many distinct points where some coordinate vanishes
    pts=[]
    for r in allr:
        if not any(abs(r-p)<1e-5 for p in pts): pts.append(r)
    pat=sorted(["".join(str(j) for j in range(5) if np.abs(roots[j]-p).min()<1e-5) for p in pts])
    dbl=[j for j in range(5) if abs(roots[j][0]-roots[j][1])<1e-5]
    ts=np.array([0.3+0.7j,-1.1+0.2j,2.0-0.5j]); res=max(abs(F([M[0,j]+M[1,j]*t+M[2,j]*t*t for j in range(5)])) for t in ts)
    print("common root:",len(common),"| coordinates vanishing together at points:",pat,"| tangent to coordinate hyperplanes:",dbl,"| residual %.1e"%res)

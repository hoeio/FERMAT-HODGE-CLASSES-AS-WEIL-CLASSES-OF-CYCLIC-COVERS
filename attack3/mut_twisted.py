# Thirteenth session: the intersection form on H_1 of the line minus N+1 points with a rank-one local system (regularised
# intervals between consecutive real points; matrix recalled from Kita-Yoshida and tested here, not taken on trust):
#   A[j][j] = -(c_j c_{j+1} - 1)/((c_j - 1)(c_{j+1} - 1)),  A[j][j+1] = 1/(c_{j+1} - 1),  A[j+1][j] = c_{j+1}/(c_{j+1} - 1),
# c_j = exp(2 pi i t a_j/m).  i*A is hermitian.  Tests: (1) its signature equals the Hodge numbers of the eigen-part for every
# unit t; (2) |det A| = |1 - c_inf| / prod |1 - c_j| with c_inf the monodromy at infinity (product of the others, inverted).
import numpy as np
from math import gcd
def form(a_fin,m,t):
    c=[np.exp(2j*np.pi*((t*x)%m)/m) for x in a_fin]; N=len(c); A=np.zeros((N-1,N-1),dtype=complex)
    for j in range(N-1):
        A[j,j]=+(c[j]*c[j+1]+1)/((c[j]-1)*(c[j+1]-1))
        if j+1<N-1:
            A[j,j+1]=1/(c[j+1]-1); A[j+1,j]=c[j+1]/(c[j+1]-1)
    return A,c
for name,m,a in (("E55",110,(1,31,71,81,91,55)),("degree 33",33,(1,31,4,25,16,22)),("E68",204,(1,13,53,77,157,161,169,185)),
                 ("E55 threefold piece",55,(1,26,16,31,36)),("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46))):
    U=[t for t in range(1,m) if gcd(t,m)==1]; ok_sig=True; ok_det=True; herm=0; sigs=set()
    a_fin=a[:-1]                                    # last point at infinity
    for t in U:
        A,c=form(a_fin,m,t); H=1j*A; herm=max(herm,np.abs(H-H.conj().T).max())
        ev=np.linalg.eigvalsh((H+H.conj().T)/2); pos=int((ev>1e-9).sum()); neg=int((ev<-1e-9).sum())
        h10=sum((t*x)%m for x in a)//m-1; rank=len(a)-2
        sigs.add((pos,neg))
        if {pos,neg}!={h10,rank-h10}: ok_sig=False
        cinf=1/np.prod(c)
        if abs(abs(np.linalg.det(A))-abs(1-cinf)/np.prod([abs(1-x) for x in c]))>1e-8*abs(np.linalg.det(A)): ok_det=False
    print(name,"| hermitian defect %.1e | signatures seen"%herm,sorted(sigs),"| signature = Hodge numbers at every unit:",ok_sig,"| determinant formula:",ok_det)

# Referee: own build of the tridiagonal twisted intersection matrix (as recalled from Kita-Yoshida); tests on UNBALANCED tuples
# with a fixed orientation (pos == h01 or pos == h10 consistently), and the exact determinant (not only its absolute value).
import numpy as np, random
from math import gcd
def mat(alpha):               # alpha_j in (0,1): exponents at the finite points x_0<...<x_n ; returns n x n
    c=np.exp(2j*np.pi*np.array(alpha)); n=len(c)-1; A=np.zeros((n,n),complex)
    for j in range(n):
        A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))
        if j+1<n: A[j,j+1]=1/(c[j+1]-1); A[j+1,j]=c[j+1]/(c[j+1]-1)
    return A,c
rnd=random.Random(3); bad=0; tot=0; orient=set(); detdev=0
for trial in range(400):
    m=rnd.choice([7,11,12,13,15,20,33,35,60]); n=rnd.choice([2,3,4,5,6])
    a=[rnd.randrange(1,m) for _ in range(n+1)]; ainf=(-sum(a))%m
    if ainf==0: continue
    for t in [t for t in range(1,m) if gcd(t,m)==1]:
        al=[(t*x%m)/m for x in a]+[(t*ainf%m)/m]
        if any(x==0 for x in al): continue
        tot+=1
        A,c=mat(al[:-1]); H=1j*A
        if np.abs(H-H.conj().T).max()>1e-9: bad+=1; continue
        ev=np.linalg.eigvalsh(H); pos=int((ev>1e-9).sum()); neg=int((ev<-1e-9).sum())
        s=round(sum(al)); h10=s-1; h01=n-h10        # one of the two conventions
        if pos+neg!=n: bad+=1; continue
        orient.add("pos=h10" if (pos==h10 and pos!=h01) else "pos=h01" if (pos==h01 and pos!=h10) else "balanced" if pos==h10 else "MISMATCH")
        pred=(1-np.prod(c))/np.prod(1-c)             # exact prediction up to sign (-1)^n
        detdev=max(detdev,min(abs(np.linalg.det(A)-pred),abs(np.linalg.det(A)+pred))/abs(pred))
print("cases",tot,"non-hermitian or degenerate:",bad,"| orientation outcomes:",orient,"| max relative deviation of det A from +-(1-prod c)/prod(1-c): %.1e"%detdev)

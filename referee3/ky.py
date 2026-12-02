import numpy as np, cmath, random
random.seed(1)
bad=0
for trial in range(2000):
    m=random.choice([33,55,110,69,84,39,204]); n=random.choice([2,3,4,6])
    while True:
        a=[random.randrange(1,m) for _ in range(n+1)]
        if sum(a)%m: break
    c=[cmath.exp(2j*cmath.pi*x/m) for x in a]
    A=np.zeros((n,n),complex)
    for j in range(n):
        A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))
        if j+1<n:
            A[j,j+1]=1/(c[j+1]-1); A[j+1,j]=c[j+1]/(c[j+1]-1)
    d=np.linalg.det(A); P=np.prod(c); t=(1-P)/np.prod([1-x for x in c])
    herm=abs(1j*A-(1j*A).conj().T).max()
    pos=sum(np.linalg.eigvalsh(1j*A)>0)
    w=sum(x/m for x in a)+ ((-sum(a))%m)/m   # <a> with a_{n+1}
    if min(abs(d-t),abs(d+t))>1e-8*max(1,abs(t)) or herm>1e-9 or pos not in (round(w)-1,n+1-round(w)): bad+=1
print("bad",bad)

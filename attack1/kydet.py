import sympy as sp
for n in (2,3,4,5):
    c=sp.symbols('c0:%d'%(n+1))
    A=sp.zeros(n,n)
    for j in range(n):
        A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))
        if j+1<n:
            A[j,j+1]=1/(c[j+1]-1); A[j+1,j]=c[j+1]/(c[j+1]-1)
    d=sp.factor(A.det()); P=1
    for x in c: P*=x
    r=sp.simplify(d/((1-P)/sp.prod([1-x for x in c])))
    print(n,r)

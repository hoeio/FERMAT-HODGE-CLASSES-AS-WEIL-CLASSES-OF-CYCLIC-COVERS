# Independent brute-force check of plurigenera P_n (n <= N) for the cyclic threefold quotient attached
# to a 5-tuple b of degree m.  A monomial n-canonical form is x^beta * omega^n with sum(beta) = n(m-5);
# it is K_b-invariant iff beta_i + n = t*b_i (mod m) for one t; it extends to a resolution only if
# (beta + n).v >= n*m for every v >= 0 with b.v = 0 (mod m) and at least two zero entries.
import sys, itertools
import numpy as np
def valuations(b,m,bound=12):
    n=len(b); B=np.array(b); V=[]
    for S in itertools.combinations(range(n),n-2):          # supports with (at least) two zeros
        G=np.array(list(itertools.product(range(bound+1),repeat=len(S))),dtype=np.int64)
        ok=G[(G@B[list(S)])%m==0]
        for g in ok:
            if g.any():
                v=[0]*n
                for i,s in enumerate(S): v[s]=int(g[i])
                V.append(tuple(v))
    V=sorted(set(V),key=sum); mins=[]
    for v in V:
        if not any(all(x<=y for x,y in zip(u,v)) for u in mins): mins.append(v)
    return np.array(mins)
def P(b,m,N,V):
    n5=len(b); out=[]
    for n in range(1,N+1):
        cnt=0
        for t in range(m):
            r=[(t*x)%m for x in b]
            need=n*m-sum(r)
            if need<0 or need%m: continue
            J=need//m
            for js in itertools.product(range(J+1),repeat=n5):
                if sum(js)!=J: continue
                e=[ri+m*j for ri,j in zip(r,js)]          # e = beta + n
                if min(e)<n: continue
                if (V@np.array(e)>=n*m).all(): cnt+=1
        out.append(cnt)
    return out
if __name__=="__main__":
    cases=[(44,(1,5,24,37,21)),(44,(9,26,33,41,23)),(52,(1,4,17,50,32)),(52,(21,29,41,45,20)),(114,(1,27,33,110,57)),(114,(13,60,103,109,57)),(70,(20,24,42,62,62)),(102,(1,7,51,78,67)),(102,(55,57,68,91,35))]
    for m,b in cases:
        V=valuations(b,m); print(m,b,"valuations used:",len(V),"plurigenera P_1..P_6:",P(b,m,6,V),flush=True)
    # controls: 5-tuples that carry a holomorphic 3-form (degree 110 pieces), where P_1 must be > 0
    for m,b in [(110,(1,24,62,71,62)),(10,(1,1,1,1,6)),(5,(1,1,1,1,1))]:
        if sum(b)%m: continue
        V=valuations(b,m,bound=10); print("control",m,b,"P_1..P_4:",P(b,m,4,V),flush=True)

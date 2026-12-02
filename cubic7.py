# Which level-one 7-tuples of degree m have a cubic model?  A pair-free 7-tuple needs seven zero-sum triples of
# entries (repetitions allowed) covering every index exactly three times, with non-singular incidence matrix.
import sys, itertools, numpy as np
m=int(sys.argv[1]); T=np.loadtxt('lev7_%d.txt'%m,dtype=np.int64)
tri=list(itertools.combinations_with_replacement(range(7),3))
cnt=np.zeros(len(T),dtype=np.int64); hit=np.zeros((len(T),len(tri)),dtype=bool)
for j,(a,b,c) in enumerate(tri):
    z=((T[:,a]+T[:,b]+T[:,c])%m==0); hit[:,j]=z; cnt+=z
print(m,"7-tuples:",len(T),"| with at least 7 zero-sum triples:",int((cnt>=7).sum()),"| max:",int(cnt.max()))
ok=[]
for i in np.nonzero(cnt>=7)[0]:
    tr=[tri[j] for j in np.nonzero(hit[i])[0]]
    # choose 7 triples covering each index exactly 3 times with non-singular matrix
    def dfs(start,rem,ch):
        if len(ch)==7:
            if not any(rem):
                E=np.zeros((7,7))
                for k,t in enumerate(ch):
                    for x in t: E[x,k]+=1
                return abs(np.linalg.det(E))>0.5
            return False
        for s in range(start,len(tr)):
            t=tr[s]; r=list(rem); good=True
            for x in t:
                r[x]-=1
                if r[x]<0: good=False
            if good and dfs(s,r,ch+[t]): return True
        return False
    if dfs(0,[3]*7,[]): ok.append(tuple(int(v) for v in T[i]))
print(m,"7-tuples with a cubic model:",len(ok)); print(ok[:10])
np.save('cubic7_%d.npy'%m,np.array(ok))

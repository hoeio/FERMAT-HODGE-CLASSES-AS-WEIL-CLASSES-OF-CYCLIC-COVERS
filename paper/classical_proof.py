# For each example six-tuple: is there an elementary (Shioda) proof of algebraicity?
#  (i)  a zero-sum pair, or two zero-sum triples;
#  (ii) a splitting into two triples S, S' such that (S, -sum S) and (S', -sum S') are Hodge classes of the Fermat surface
#       (weight 2 at every unit): then V(a) = V(S,-s) (x) V(S',s) by the inductive structure and both factors are divisor classes.
import itertools
from math import gcd
def analyse(m,a):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    pairs=[(x,y) for x,y in itertools.combinations(a,2) if (x+y)%m==0]
    triples=[S for S in itertools.combinations(range(6),3) if 0 in S and sum(a[i] for i in S)%m==0]
    good=[]
    for S in itertools.combinations(range(6),3):
        if 0 not in S: continue
        s=sum(a[i] for i in S)%m
        if s==0: continue
        A=[a[i] for i in S]+[(-s)%m]; B=[a[i] for i in range(6) if i not in S]+[s]
        if all(sum((t*x)%m for x in A)//m==2 for t in U) and all(sum((t*x)%m for x in B)//m==2 for t in U): good.append((tuple(A),tuple(B)))
    return pairs,triples,good
for m,a in ((33,(1,4,16,25,31,22)),(66,(1,25,31,37,49,55)),(84,(1,25,37,43,67,79)),(39,(1,14,16,22,29,35)),(78,(1,29,35,53,55,61)),(78,(1,25,43,49,55,61)),(126,(1,65,67,71,79,95)),(110,(1,31,71,81,91,55))):
    pairs,triples,good=analyse(m,a)
    print("degree",m,a,"| zero-sum pairs:",pairs,"| two zero-sum triples:",bool(triples),"| splittings into two surface Hodge classes:",good[:2] if good else "none")

# (iii) chains: for an ordering of the entries the inductive structure gives four curve characters; if they can be paired so that
#       the two characters of each pair have complementary types at every unit, the class is a product of two (1,1)-classes on
#       products of two Fermat curves (Lefschetz).  Search all orderings.
print()
def chain(a,m):
    out=[]; s=a[0]
    for k in range(1,len(a)-1):
        if s%m==0 or a[k]%m==0 or (s+a[k])%m==0: return None
        out.append((s%m,a[k]%m,(-s-a[k])%m)); s+=a[k]
    return out
for m,a in ((33,(1,4,16,25,31,22)),(66,(1,25,31,37,49,55)),(84,(1,25,37,43,67,79)),(126,(1,65,67,71,79,95)),(78,(1,29,35,53,55,61)),(110,(1,31,71,81,91,55))):
    U=[t for t in range(1,m) if gcd(t,m)==1]; found=None
    for p in itertools.permutations(a):
        ch=chain(p,m)
        if ch is None: continue
        ty=[tuple(1 if sum((t*x)%m for x in c)==m else 0 for t in U) for c in ch]
        for (i,j),(k,l) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
            if all(x+y==1 for x,y in zip(ty[i],ty[j])) and all(x+y==1 for x,y in zip(ty[k],ty[l])): found=(p,ch,(i,j),(k,l)); break
        if found: break
    print("degree",m,a,"| chain with complementary pairs:",found if found else "none")

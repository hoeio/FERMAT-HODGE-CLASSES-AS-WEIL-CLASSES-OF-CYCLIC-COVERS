# Twelfth session, creative: the configuration c_E = { x(kP) : k = 1..5 } (and infinity) where P generates the canonical
# subgroup of order 11 (kernel of the ramified prime above 11) of an elliptic curve with CM by Q(sqrt -55), reduced mod p.
# Exponents: a_k = the element of {1,31,81,91,71} (mod 110) congruent to k^(2j) mod 11, j = 1..4; infinity gets 55 automatically.
# Tests at that configuration:  (i) fourfold class: do two Frobenius eigenvalues on the rank-4 part multiply to p * root of unity?
#                               (ii) threefold piece: is an eigenvalue of the rank-3 part a root of unity times the CM value?
import numpy as np, itertools, sys
p=int(sys.argv[1]); tr_abs=int(sys.argv[2]); yy=int(sys.argv[3])       # 4p = tr^2 + 55 y^2
fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
g=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fs))
ind=np.zeros(p,dtype=np.int64); x=1
for k in range(p-1): ind[x]=k; x=x*g%p
leg=np.zeros(p,dtype=np.int64); leg[1:]=np.where(ind[1:]%2==0,1,-1)
d=next(d for d in range(2,p) if leg[d]==-1)
# find a curve y^2 = x^3 + A x + B with trace +-tr_abs
xs=np.arange(p); found_all=[]; JMAX=int(sys.argv[4]) if len(sys.argv)>4 else 8
for A in range(1,p):
    base=(xs**3+A*xs)%p
    vals=(base[None,:]+np.arange(p)[:,None])%p            # rows: B
    tr=-leg[vals].sum(axis=1)
    hits=np.nonzero(np.abs(tr)==tr_abs)[0]
    hits=[B for B in hits if (4*A**3+27*B*B)%p]
    for B_ in hits: found_all.append((A,int(B_),int(tr[B_])))
    if len({(1728*4*a**3*pow((4*a**3+27*b*b)%p,p-2,p))%p for a,b,_ in found_all})>=JMAX: break
seen=set(); curves=[]
for a,b,t_ in found_all:
    jv=(1728*4*a**3*pow((4*a**3+27*b*b)%p,p-2,p))%p
    if (jv,t_) not in seen: seen.add((jv,t_)); curves.append((a,b,t_))
A,B,t=curves[0]; print("p =",p,"| curves with |trace| =",tr_abs,":",len(curves))
for A,B,t in curves:
  print('curve A=%d B=%d trace %d j=%d'%(A,B,t,(1728*4*A**3*pow((4*A**3+27*B*B)%p,p-2,p))%p))
  # x-only arithmetic
  inv=lambda v: pow(int(v)%p,p-2,p)
  def xdbl(X):          # x(2Q) from x(Q)
      num=(X*X-A)**2-8*B*X; den=4*(X**3+A*X+B)
      return None if den%p==0 else num*inv(den)%p
  def xadd(X1,X2,Xd):   # x(Q1+Q2) from x(Q1), x(Q2), x(Q1-Q2), affine, all finite and X1 != X2
      num=(X1*X2-A)**2-4*B*(X1+X2); den=(X1-X2)**2*Xd
      return None if den%p==0 else num*inv(den)%p
  def multiples(X):     # x(kQ), k = 1..6 ; None = infinity
      out=[X,xdbl(X)]
      for k in range(3,7):
          a,b_,c=out[k-2],out[0],out[k-3]
          if a is None: out.append(None); continue
          if a==b_: out.append(None if xdbl(a) is None else None); continue
          out.append(xadd(a,b_,c))
      return out
  cands=[]
  for X in range(p):
      m_=multiples(X)
      if None in m_[:5]: continue
      # order 11: x(5Q) = x(6Q)
      if m_[4]==m_[5] and len(set(m_[:5]))==5: cands.append(tuple(m_[:5]))
  orb={tuple(sorted(c)) for c in cands}
  print("x-coordinates of rational-x subgroups of order 11:",orb)
  if not orb: continue
  c=(p-1)//110
  def rankpoly(pts,ex,m,n):
      cc=(p-1)//m
      ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
      for pj,bj in zip(pts,ex):
          v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*(bj%m)*cc)%(p-1)
      S1=np.exp(2j*np.pi*e[ok]/(p-1)).sum()+1
      X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
      for pj,bj in zip(pts,ex):
          v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*(bj%m)*cc)%(p-1)
      S2=np.exp(2j*np.pi*e2[ok2]/(p-1)).sum()+1
      e1=-S1; e2s=(e1*e1+S2)/2
      if n==4:
          e4=p*p*e2s/np.conj(e2s); e3=e4*np.conj(e1)/p; return np.roots([1,-e1,e2s,-e3,e4])
      e3=p*e2s/np.conj(e1); return np.roots([1,-e1,e2s,-e3])
  pi0=(tr_abs+1j*yy*55**0.5)/2
  for conf in orb:
      start=[cnd for cnd in cands if tuple(sorted(cnd))==conf][0]       # (x(P),x(2P),...,x(5P))
      for j in (1,2,3,4):
          res4={1:1,9:31,4:81,3:91,5:71}; res3={1:1,4:26,5:16,9:31,3:36}
          ex4=[res4[pow(k,2*j,11)] for k in range(1,6)]; ex3=[res3[pow(k,2*j,11)] for k in range(1,6)]
          # the point at infinity carries 55 (fourfold) / 0 (threefold) automatically: sums are 275 and 110
          al=rankpoly(start,ex4,110,4)
          pr=sorted(min(v%1,1-v%1) for v in [np.angle(al[i]*al[k]/p)*220/(2*np.pi) for i,k in itertools.combinations(range(4),2)])
          al3=rankpoly(start,ex3,55,3)
          cm=sorted(min(v%1,1-v%1) for v in [np.angle(a_/q)*220/(2*np.pi) for a_ in al3 for q in (pi0,np.conj(pi0),-pi0,-np.conj(pi0))])
          print("  j =",j,"exponents",ex4,"| fourfold: distance of 220*arg(a_i a_k/p)/2pi to an integer, smallest two:",np.round(pr[:2],4),
                "| threefold",ex3,": distance for arg(alpha/pi), smallest:",np.round(cm[:2],4))

# Independent test of the degree-25 claim.
# Claim: [W] = 10 h^2 + sum over the 480 standard characters a (trivial on Stab W) of w_a, each |w_a|^2 = 125.
# Then for g in G:  W.gW = 2500 + 125 * sum_a a(g).   Compare with direct geometry.
import cmath
from itertools import permutations
m=25; z=cmath.exp(2j*cmath.pi/m); w=z**5
chars=[tuple((-b+5*k)%m for k in p)+(5*b,) for b in range(1,5) for p in permutations(range(5))]
def predicted(g): return 2500+125*sum(z**(sum(a*x for a,x in zip(c,g))%m) for c in chars).real

# geometry of W ∩ gW for g=(0,0,1,1,3,g5): y-part is {e1=e1^g=0, p2=p2^g=0} in P^4
A=w+w*w; B=-(1+w+w*w); QB=-1/(1+w); QA=-w/(1+w)           # with y4=1
pts=[]
for s,q in ((A,QA),(B,QB)):
    disc=cmath.sqrt(2*q-s*s); pts.append([((s+disc)/2,(s-disc)/2),((s-disc)/2,(s+disc)/2)])
ypts=[(*p,*r,1) for p in pts[0] for r in pts[1]]
g=(0,0,1,1,3)
for y in ypts:  # verify they solve all four equations and avoid coordinate hyperplanes
    r=[sum(y),sum(w**gi*v for gi,v in zip(g,y)),sum(v*v for v in y),sum(w**(2*gi)*v*v for gi,v in zip(g,y))]
    assert max(map(abs,r))<1e-9 and min(map(abs,y))>1e-3
assert len({tuple(round(v.real,6)+1j*round(v.imag,6) for v in y) for y in ypts})==4
# all y_i != 0, points reduced => W∩gW is: empty if x5-equations differ (forces prod x_i = 0),
# else 4 * 5^5/5 * 5 = 12500 reduced points.
print("g5  geometric  predicted")
for g5 in range(5):
    s=(5*g5-sum(g))%25
    print(g5, 12500 if s==0 else 0, round(predicted(g+(g5,)),6))
# second family g=(0,0,0,1,1,g5): scheme length computed by hand = 50*10*5 = 2500
print("g=(0,0,0,1,1,*): hand-computed length 2500, predicted", {round(predicted((0,0,0,1,1,g5)),6) for g5 in range(5)})
# excess case: sum over the five eta-translates must equal W.(50 h^2) = 12500
print("sum over eta-translates:", round(sum(predicted((0,0,0,0,0,j)) for j in range(5)),6), "expected 12500; W.W =",round(predicted((0,)*6)))

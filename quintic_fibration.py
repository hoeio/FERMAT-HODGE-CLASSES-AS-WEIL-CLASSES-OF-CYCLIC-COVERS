# The cyclic quintic X: sum u_j^3 u_{j+1}^2 = 0 is fibred in plane cubics: on the plane u2 = a u0, u3 = b u0
# F = u0^2 * G,  G = u0 u1^2 + a^2 u1^3 + a^3 b^2 u0^3 + b^3 u0 u4^2 + u4^3.
# After rescaling: U^3 + U^2 + W^3 + lam W^2 + mu = 0 with lam^3 = a^4 b^9, mu = a^7 b^2 (a degree-55 monomial map).
# Elliptic curve: y^2 = D(k), lines W = -U + k through the point (1:-1:0).
import sympy as sp
u0,u1,u2,u3,u4,a,b,lam,mu,k,U=sp.symbols('u0 u1 u2 u3 u4 a b lam mu k U')
F=u0**3*u1**2+u1**3*u2**2+u2**3*u3**2+u3**3*u4**2+u4**3*u0**2
G=sp.factor(F.subs({u2:a*u0,u3:b*u0})); print("F on the plane:",G)
W=k-U
q=sp.Poly(sp.expand(U**3+U**2+W**3+lam*W**2+mu),U); A,B,C=q.all_coeffs()
D=sp.Poly(sp.expand(B**2-4*A*C),k); c4,c3,c2,c1,c0=D.all_coeffs()
I=sp.factor(12*c4*c0-3*c3*c1+c2**2); J=sp.factor(72*c4*c2*c0+9*c3*c2*c1-27*c4*c1**2-27*c0*c3**2-2*c2**3)
print("D(k) =",D.as_expr()); print("I =",I); print("J =",J)
disc=sp.factor(4*I**3-J**2); print("4I^3 - J^2 =",disc)
print("monomial map determinant:",sp.Matrix([[4,9],[7,2]]).det())
# --- level curves of j ---
x,y,c=sp.symbols('x y c')
jj=sp.simplify(1728*4*I**3/(4*I**3-J**2))
jxy=sp.factor(jj.subs({mu:x/27}).subs(lam**3,(y-x)/4).subs(lam**6,((y-x)/4)**2))
print("j(x,y) with x=27mu, y=4lam^3+27mu:",jxy)
print("j on the curve y = x/(1+c(x+4)):",sp.factor(sp.simplify(jxy.subs(y,x/(1+c*(x+4))))))
# a^55 = mu^9 / (lam^3)^2 on that curve: branch points of the 55-fold cover of the level curve
a55=sp.factor(sp.simplify((x/27)**9/(((y-x)/4)**2).subs(y,x/(1+c*(x+4)))))
print("a^55 on the level curve:",a55)

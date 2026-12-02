# Twelfth session: explicit lift of the rotation for the symmetric configurations of E68 and E69 (and E55, degree 33 again).
# Curve: y^m = t^{a0} * prod_{k<N} (t - z^k)^{e_k},  z = exp(2 pi i/N), e_k = u^k mod m.
# sigma(t,y) = (z t, c * y^u * t^{-r} * prod (t - z^k)^{-q_k}),  u e_k = e_{k+1} + m q_k,  u a0 = a0 + m r,  c^m = z^{a0 + sum e}.
import mpmath as mp
mp.mp.dps=80
def test(name,m,u,N,a0):
    e=[pow(u,k,m) for k in range(N)]; z=mp.e**(2j*mp.pi/N); zeta=mp.e**(2j*mp.pi/m)
    q=[(u*e[k]-e[(k+1)%N])//m for k in range(N)]; assert all(u*e[k]-m*q[k]==e[(k+1)%N] for k in range(N))
    assert (u*a0-a0)%m==0; r=(u*a0-a0)//m; tot=a0+sum(e); assert tot%m==0
    c=mp.e**(2j*mp.pi*tot/(N*m))                     # one m-th root of z^tot
    F=lambda t: t**a0*mp.fprod([(t-z**k)**e[k] for k in range(N)])
    sig=lambda t,y: (z*t, c*y**u*t**(-r)*mp.fprod([(t-z**k)**(-q[k]) for k in range(N)]))
    t0=mp.mpc('0.37','0.81'); y0=mp.root(F(t0),m)
    t1,y1=sig(t0,y0); on=abs(y1**m/F(t1)-1)
    t2,y2=sig(t0,zeta*y0); norm=abs(y2/y1-zeta**u)
    t,y=t0,y0
    for i in range(N): t,y=sig(t,y)
    j=mp.arg(y/y0)*m/(2*mp.pi); jj=int(mp.nint(j))%m
    s=sum(pow(u,i,m) for i in range(N))%m
    # other lifts: (sigma g^k)^N = sigma^N g^{k s}; is some lift of order N?
    fix=[k for k in range(m) if (jj+k*s)%m==0]
    print(name,": on curve %.1e | sigma g = g^u sigma %.1e | sigma^N = g^%d (non-integrality %.1e) | 1+u+..+u^(N-1) = %d mod %d | a lift of order N exists: %s"%(on,norm,jj,abs(j-mp.nint(j)),s,m,bool(fix)))
test("E55  (m=110, u=31, 5 points, t^55)",110,31,5,55)
test("deg 33 (m=33, u=4, 5 points, t^22)",33,4,5,22)
test("E68  (m=204, u=53, 8 points)",204,53,8,0)
test("E69  (m=69, u=4, 11 points, t^46)",69,4,11,46)
test("E55 threefold (m=55, u=26, 5 points)",55,26,5,0)
test("deg 78, (1,29,35,53,55,61) (m=78, u=29, 6 points)",78,29,6,0)
test("deg 78, (1,25,43,49,55,61) (m=78, u=43, 6 points)",78,43,6,0)
test("deg 66 (m=66, u=25, 5 points, t^55)",66,25,5,55)
test("deg 84 (m=84, u=79, 6 points)",84,79,6,0)
test("deg 39 (m=39, u=29, 6 points)",39,29,6,0)

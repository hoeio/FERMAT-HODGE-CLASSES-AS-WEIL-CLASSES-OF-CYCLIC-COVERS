# Round 2: feed mutated copies of the checked scripts to the acceptance rules of paper/verify_all.py (rules read from its source, not edited).
# usage: python3 attack3/mutate_driver.py  -> prints for each mutation whether the driver's rule would say ok (=mutation NOT detected)
import re,subprocess,sys,os
src=open('paper/verify_all.py').read()
i=src.index('checks=['); j=src.index('\n]\n',i)+2
ns={'T':'True'}; exec(src[i:j],ns); checks=ns['checks']
env=dict(os.environ); env['PYTHONPATH']='.'+os.pathsep+'attack3'
def judge(script,args,need,forbid):
    r=subprocess.run([sys.executable,script]+args,capture_output=True,text=True,env=env); why=[]
    if r.returncode: why.append("exit %d"%r.returncode)
    for pat,k in need:
        c=len(re.findall(pat,r.stdout,re.M))
        if c<k: why.append("pattern %r %d<%d"%(pat[:30],c,k))
    for pat in forbid:
        if re.search(pat,r.stdout,re.M): why.append("forbidden %r"%pat)
    return why
def mutate(orig,subs,tag,what):
    s=open(orig).read(); 
    for a,b in subs:
        assert a in s,(orig,a); s=s.replace(a,b)
    path='attack3/mut2/%s_%s'%(tag,os.path.basename(orig)); open(path,'w').write(s)
    ents=[c for c in checks if c[1]==orig]
    for name,script,args,need,forbid in ents:
        why=judge(path,args,need,forbid)
        print("%-9s %-34s %s\n          -> %s"%("DETECTED" if why else "MISSED",orig+" "+" ".join(args),what,"; ".join(why)[:150] if why else "driver rule says ok"),flush=True)
M=mutate
# 1 wrong tuples / counts / primes
M('attack3/check1.py',[('[(1,(1,25,44,62)),(-1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))]','[(1,(1,25,44,62)),(1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))]')],'m1','sign of one term of certificate (b) flipped (identity now false)')
M('attack3/check1.py',[('("E68",204,(1,13,53,77,157,161,169,185),53)','("E68",204,(1,13,53,77,157,161,169,185),13)'),('("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46),4)','("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46),16)')],'m2','wrong generators u for E68 and E69 (u=13 of order 4; u=16)')
M('attack3/check1.py',[('("E55",110,(1,31,71,81,91,55),31)','("E55",110,(1,31,81,91,71,56),31)')],'m3','E55 tuple with 56 instead of 55')
M('referee2/k0test.py',[('out[min(cos)]=-sum(int(n1[k])*cmath.exp(2j*cmath.pi*((t*k)%m)/m) for k in range(m))','out[min(cos)]=-sum(int(n1[k])*cmath.exp(2j*cmath.pi*((1*k)%m)/m) for k in range(m))')],'m4','all four traces made EQUAL (the conclusion "pairwise distinct" is false)')
M('split_type2.py',[('("E55",110,(1,31,71,81,91,55))','("E55",110,(1,31,71,81,91,55)),("E55",126,(1,65,67,71,79,95))'),('cases=[','cases=[("bogus",78,(1,29,35,53,55,61)),')],'m5','split_type2: extra NOT-ESTABLISHED rows; positive verdicts are not required at all')
M('split_type2.py',[('elif len(ram)==0: concl="split type"','elif len(ram)==0: concl="NOT ESTABLISHED"')],'m6','split_type2: every positive verdict "split type" replaced by NOT ESTABLISHED')
M('split_type.py',[('("E55 compressed, K8 = fixed field of <31>",55,[1,31,26,36,16],None)','("E55 compressed, K8 = fixed field of <31>",55,[1,54],None)')],'m7','split_type: E55 group replaced by {1,-1} (E55 line now says inert or ramified)')
M('tau_free.py',[('if not fix_inf and not fix_0: free.append(k)','if not fix_inf and not fix_0: free.append(k)\nfree=free+[0]*(33-len(free)) if len(free)<33 else free[:33]'),('(191-1)//5+1)','(191-1)//5+1)\n')],'m8','tau_free: (control) harmless edit')
M('tau_free.py',[('fix_0=any(','fix_0=False and any(')],'m9','tau_free: fixed points over 0 ignored (count becomes 44)')
M('sigma_lift_general.py',[('norm=abs(y2/y1-zeta**u)','norm=abs(y2/y1-zeta**(u+1))')],'m10','sigma_lift: the test sigma g = g^u sigma replaced by a false relation (residual O(1))')
M('sigma_lift_general.py',[('c*y**u*t**(-r)','c*y**u*t**(-r)*(1+t)')],'m11','sigma_lift: lift multiplied by (1+t): no longer maps the curve to itself')
M('det_exact.py',[("return abs(J-pred)/abs(J)","return min(abs(J-pred)/abs(J),3e-12)")],'m12','det_exact: error capped at 3e-12 (paper claims < 1e-12)')
M('weil_quartic.py',[('if phi%4 or phi//4 not in (4,5,6): continue','if phi%4 or phi//4 not in (4,5,6): continue\n    if m==84: m_=m')],'m13','weil_quartic: (control) harmless edit')
M('paper/classical_proof.py',[('for m,a in ((33,(1,4,16,25,31,22)),(66,(1,25,31,37,49,55)),(84,(1,25,37,43,67,79)),(39,(1,14,16,22,29,35)),(78,(1,29,35,53,55,61)),(78,(1,25,43,49,55,61)),(126,(1,65,67,71,79,95)),(110,(1,31,71,81,91,55))):','for m,a in ((78,(1,29,35,53,55,61)),(110,(1,31,71,81,91,55))):')],'m14','classical_proof: six of the eight example tuples dropped')
M('referee3/irred.py',[('(39,(1,14,16,22,29,35),(79,157,313)),(25','(39,(1,14,16,22,29,35),(79,157,547)),(25')],'m15','irred: wrong prime 547 for (d) in the irreducibility loop')
M('attack3/check4.py',[('("(d) 39",39,29,None,(79,157,313))','("(d) 39",39,29,None,(79,157,547))')],'m16','check4: prime 547 instead of 313 for (d)')
M('verify12.py',[('tt=rng.normal(size=3)+1j*rng.normal(size=3)','tt=rng.normal(size=3)+1j*rng.normal(size=3)'),('coef=np.linalg.solve(V,Mv[:4]/lam[:4])','coef=np.linalg.solve(V,Mv[:4]/lam[:4])+1')],'m17','verify12: recovered divisor is wrong (coefficients shifted)')
M('twisted_form.py',[('if {pos,neg}!={h10,rank-h10}: ok_sig=False','if {pos,neg}!={h10,rank-h10}: ok_sig=False\n        herm=0')],'m18','twisted_form: hermitian defect not reported (set to 0)')
M('twisted_form.py',[('A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))','A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))'),('A[j,j+1]=1/(c[j+1]-1); A[j+1,j]=c[j+1]/(c[j+1]-1)','A[j,j+1]=c[j+1]/(c[j+1]-1); A[j+1,j]=1/(c[j+1]-1)')],'m19','twisted_form: off-diagonal entries transposed (A replaced by its transpose)')
M('paper/e55_link.py',[('good=check(110,a55,b55,[t for t in range(1,55) if gcd(t,55)==1])','good=[12]')],'m20','e55_link: result hard-wired')

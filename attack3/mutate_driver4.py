# Round 2: feed mutated copies of the checked scripts to the acceptance rules of paper/verify_all.py (rules read from its source, not edited).
# usage: python3 attack3/mutate_driver.py  -> prints for each mutation whether the driver's rule would say ok (=mutation NOT detected)
import re,subprocess,sys,os
src=open('paper/verify_all.py').read()
i=src.index('checks=['); j=src.index('\n]\n',i)+2
ns={'T':'True'}; exec(src[i:j],ns); checks=ns['checks']
env=dict(os.environ); env['PYTHONPATH']=os.pathsep.join(['.','attack3','attack1'])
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
    path='attack3/mut4/%s_%s'%(tag,os.path.basename(orig)); open(path,'w').write(s)
    ents=[c for c in checks if c[1]==orig]
    if not ents: print('NOT IN DRIVER',orig)
    for name,script,args,need,forbid in ents:
        why=judge(path,args,need,forbid)
        print("%-9s %-34s %s\n          -> %s"%("DETECTED" if why else "MISSED",orig+" "+" ".join(args),what,"; ".join(why)[:150] if why else "driver rule says ok"),flush=True)
M=mutate
M('attack3/check1.py',[('[(1,(1,25,44,62)),(-1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))]','[(1,(1,25,44,62)),(1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))]')],'m1','certificate (b): one sign flipped')
M('attack3/check1.py',[('print(" (a) [2a] in G_66:",cert(66,[2*x for x in (1,4,16,31,25,22)],[(1,(1,25,44,62)),(1,(2,32,33,65)),(1,(8,33,41,50))]))','print(" (a) [2a] in G_66:",cert(66,[2*x for x in (1,4,16,31,25,22)],[(1,(1,25,44,62)),(-1,(2,32,33,65)),(1,(8,33,41,50))]))')],'m1b','certificate [2a] in G_66: one sign flipped (line format "(a) [2a] in G_66: False")')
M('attack3/check4.py',[('tr=[e[0] for e in E]','tr=[E[0][0]]*4')],'n1','check4: four traces made equal')
M('split_type2.py',[('elif len(ram)==0: concl="split type"','elif len(ram)==0: concl="NOT ESTABLISHED"')],'m6','split_type2: positive verdicts destroyed')
M('sigma_lift_general.py',[('norm=abs(y2/y1-zeta**u)','norm=abs(y2/y1-zeta**(u+1))')],'m10','sigma_lift: false commutation relation')
M('det_exact.py',[("return abs(J-pred)/abs(J)","return max(abs(J-pred)/abs(J),3e-12)")],'m12','det_exact: error 3e-12 (> claimed 1e-12)')
M('paper/classical_proof.py',[('for m,a in ((33,(1,4,16,25,31,22)),(66,(1,25,31,37,49,55)),(84,(1,25,37,43,67,79)),(39,(1,14,16,22,29,35)),(78,(1,29,35,53,55,61)),(78,(1,25,43,49,55,61)),(126,(1,65,67,71,79,95)),(110,(1,31,71,81,91,55))):','for m,a in ((78,(1,29,35,53,55,61)),(110,(1,31,71,81,91,55))):')],'m14','classical_proof: six tuples dropped')
M('referee3/irred.py',[('(39,(1,14,16,22,29,35),(79,157,313)),(25','(39,(1,14,16,22,29,35),(79,157,547)),(25')],'m15','irred: prime 547 for (d)')
M('attack3/check4.py',[('("(d) 39",39,29,None,(79,157,313))','("(d) 39",39,29,None,(79,157,547))')],'m16','check4: prime 547 for (d)')
M('verify12.py',[('coef=np.linalg.solve(V,Mv[:4]/lam[:4])','coef=np.linalg.solve(V,Mv[:4]/lam[:4])+1')],'m17','verify12: recovered divisor wrong')
M('twisted_form.py',[('if {pos,neg}!={h10,rank-h10}: ok_sig=False','if {pos,neg}!={h10,rank-h10}: ok_sig=False\n        herm=0'),('A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))','A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))+(0.3 if j==0 and False else 0)')],'m18','twisted_form: hermitian defect suppressed (reported 0)')
M('attack3/check7.py',[('("ctl 48",48,13,[24,44],(97,193,241))','("ctl 48",48,13,[24,44],(97,193,337))')],'n4','check7: prime 337 instead of 241 for degree 48 (text names 241)')
M('attack3/check7.py',[('("ctl 32",32,9,[16,28],(97,193,257)),','')],'n4b','check7: degree 32 control removed')
M('attack1/prod.py',[('(39,(1,14,16,22,29,35),(79,157,313))','(39,(1,14,16,22,29,35),(79,157,547))')],'n11','prod: prime 547 for (d)')
M('referee3/k0pow.py',[('(84,(1,25,37,43,67,79),(337,421,673))','(84,(1,25,37,43,67,79),(337,421,757))')],'n12','k0pow: prime 757 for (c)')
M('attack1/disc_square.py',[("def nearint(x): return abs(x-mp.nint(x))<mp.mpf(10)**-150","def nearint(x): return abs(x-mp.nint(x))<mp.mpf(10)**-150 and False")],'n2','disc_square: test always False (control must catch)')
M('attack1/disc_square.py',[("mp.mp.dps=300","mp.mp.dps=40")],'n2b','disc_square: precision cut to 40 digits')
M('attack3/check5.py',[("H=1j*A; herm=","H=1j*A; H=(H+H.H)/2; herm=")],'n10','check5: matrix symmetrised before the hermitian test (defect hidden)')
M('weil_cm.py',[('("degree 33 (solved, cubic fourfold)",33,(1,31,4,25,16,22)),','')],'n7','weil_cm: degree-33 row (40 -> 8) removed')
M('tau_free.py',[('print("genus of the quotient by a free tau: (191-1)/5+1 =",(191-1)//5+1)','print("genus of the quotient by a free tau: (191-1)/5+1 =",(190-1)//5+2)')],'n8','tau_free: (control: 39 computed differently)')
M('attack1/sixtuples.py',[('if phi%4 or not 4<=phi//4<=6: continue','if phi%4 or not 5<=phi//4<=6: continue')],'n5','sixtuples: N=4 dropped')
M('paper/congruent184.py',[("c0=sum(1 for h,a in out if L.contains([x-y for x,y in zip(gvec(a,m),v55)]))","c0=sum(1 for h,a in out if L.contains([x-y for x,y in zip(gvec(a,m),v55)]) or True)")],'hw','(hard-wired result; inherent)')
M('attack3/check8.py',[("def is_sq_int(k): return k>=0 and isqrt(k)**2==k","def is_sq_int(k): return False")],'r1','check8: exact test always False (control must catch)')
M('attack3/check8.py',[("mp.mp.dps=250; L.mp.mp.dps=250","mp.mp.dps=250; L.mp.mp.dps=250\nmp.mp.dps=90; L.mp.mp.dps=90")],'r2','check8: precision 90 digits')
M('twisted_form.py',[('A[j,j+1]=1/(c[j+1]-1)','A[j,j+1]=1.0000001/(c[j+1]-1)')],'r3','twisted_form: off-diagonal entry perturbed by 1e-7')
M('weil_cm.py',[('("E55",110,(1,31,71,81,91,55)),("E55 threefold piece"','("E55",110,(1,31,71,81,91,55)),("E55",110,(2,62,32,52,72,110-0+2-2+55*0+0)) if False else ("E55 threefold piece"')],'r4','weil_cm: E55 row removed from last loop')
M('attack1/sixtuples.py',[('if len(H)!=N or (m-1) in H: continue','if len(H)!=N: continue')],'r5','sixtuples: -1 in H no longer excluded in second count')
M('referee/c4_twisted.py',[('for trial in range(400):','for trial in range(399):')],'r6','c4_twisted: 399 trials')
M('paper/e55_link.py',[('b55=(1,26,16,31,36)','b55=(1,26,16,31,36)[::-1]')],'r7','e55_link: (control) reordered tuple')
M('attack3/check6.py',[("for m in range(55,441,55)","for m in range(55,441,55) if m!=275 or True")],'r8','(control)')
M('attack3/check2.py',[('report(69,[("E69",(1,4,13,16,25,31,49,52,55,58,64,46))])','report(69,[("E69",(1,4,13,16,25,31,49,52,55,58,64,46))],hd=False)')],'r9','check2: E69 tested against surface lattice only (HD blocks dropped)')

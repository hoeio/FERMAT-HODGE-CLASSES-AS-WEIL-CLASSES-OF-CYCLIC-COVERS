# Round 6: mutations of paper/end_exact.py against the driver rule (rules read from paper/verify_all.py). usage: mutate_driver6.py TAG
import re,subprocess,sys,os
src=open('paper/verify_all.py').read()
i=src.index('checks=['); j=src.index('\n]\n',i)+2
ns={'T':'True'}; exec(src[i:j],ns); ent=[c for c in ns['checks'] if c[1]=='paper/end_exact.py'][0]
env=dict(os.environ); env['PYTHONPATH']=os.pathsep.join(['.','attack3','attack1'])
MUT={
 'e1':("prime 1321 instead of 331 for (a)",[('("(a)",33,(1,4,16,31,25,22),(331,661,991),33)','("(a)",33,(1,4,16,31,25,22),(1321,661,991),33)')]),
 'e2':("e_4 = p^2 instead of p^2*w (wrong root of unity)",[("E4=W*p*p;","W=C.zeta(0); E4=W*p*p;")]),
 'e3':("three_cycle: primes no longer required to split totally in K+",[("if m%l and (l%m) in HH and sqfree_mod(Gp,y,l):","if m%l and sqfree_mod(Gp,y,l):")]),
 'e4':("(iv): search for l starts at 13: other triples than those quoted in the paper",[("for l in sp.primerange(5,400):","for l in sp.primerange(13,400):")]),
 'e5':("(ii): R replaced by 1 (certificate proves nothing about roots of unity)",[("c=charpoly_mod(matpow(M,R,l),l)","c=charpoly_mod(matpow(M,1,l),l)")]),
 'e6':("(iv): 'l does not divide the discriminants' dropped",[("if sqfree_mod(Gs[p],x,l) and sqfree_mod(Gs[q],x,l) and pattern(Gs[p],l)!=pattern(Gs[q],l)","if pattern(Gs[p],l)!=pattern(Gs[q],l)")]),
 'e7':("point at infinity omitted in S_1 and S_2",[("h1[0]+=1","h1[0]+=0"),("h2[0]+=1","h2[0]+=0")]),
}
tag=sys.argv[1]; what,subs=MUT[tag]; s=open('paper/end_exact.py').read()
for a,b in subs:
    assert a in s,a; s=s.replace(a,b)
path='attack3/mut6/%s_end_exact.py'%tag; open(path,'w').write(s)
name,script,args,need,forbid=ent
r=subprocess.run([sys.executable,path]+args,capture_output=True,text=True,env=env); why=[]
if r.returncode: why.append("exit %d (%s)"%(r.returncode,r.stderr.strip().split("\n")[-1][:80]))
for pat,k in need:
    c=len(re.findall(pat,r.stdout,re.M))
    if c<k: why.append("pattern %r %d<%d"%(pat[:30],c,k))
for pat in forbid:
    if re.search(pat,r.stdout,re.M): why.append("forbidden %r"%pat)
cert=re.findall(r"non-isomorphism certificate .*: (\(\d+, \d+, \d+), ",r.stdout)
print("%-9s %s: %s -> %s | triples printed: %s"%("DETECTED" if why else "MISSED",tag,what,"; ".join(why)[:200] if why else "driver rule says ok",cert),flush=True)

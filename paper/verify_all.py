#!/usr/bin/env python3
# Runs the checks the paper relies on.  Run from the project root:  python3 paper/verify_all.py
# A check passes only if the script exits 0 AND its output contains every required pattern the stated
# number of times AND none of the forbidden ones.  So a script that prints a wrong conclusion fails here.
# Entry: (label, script, args, [(regex, minimum count)], [forbidden regex]).   Needs numpy, mpmath, sympy; Lean 4 for the last two.
import subprocess, sys, time, os, re, shutil
T=r"True"
checks=[
 ("thm:map symbolic identity and recovery of the divisor","verify12.py",[],[(r"simplifies to 0",2),(r"recovered = original: True \| sum M < 1e-12: True",1)],[]),
 ("thm:frob, 39 cases (floating point; e_n via functional equation)","det_exact.py",[],[(r"worst so far [0-9.]+e-1[3-9] \(cases so far: 39\)",1)],[]),
 ("thm:frob, e_n by direct divisor sums; (KY) orientation and determinant sign, 40 digits","attack3/check5.py",[],[(r"rel\.err=[0-9.]+e-1[2-9]",5),(r"max hermitian defect \de-(3|4)\d \| pos==h10 & neg==h01 at every unit: True",5),(r"signs seen \[1\]",5)],[r"signs seen \[(?!1\])"]),
 ("thm:frob by point counts over extensions, 24 cases, 8 with a point at infinity","referee/c1_det.py",[],[(r"e_n\| = [0-9.]+e-1[0-9]",24),(r"inf=True",8)],[r"e_n\| = [0-9.]+e-0"]),
 ("(KY): exact determinant identity, symbolic, n=2..5","attack1/kydet.py",[],[(r"^[2-5] 1$",4)],[]),
 ("(KY): 4890 (character, unit) pairs, orientation","referee/c4_twisted.py",[],[(r"cases 4890 non-hermitian or degenerate: 0",1),(r"deviation of det A .*e-1[0-9]",1)],[]),
 ("(KY) for the table characters","twisted_form.py",[],[(r"hermitian defect \d\.\de-1[3-9] .*signature = Hodge numbers at every unit: True \| determinant formula: True",5)],[r"False"]),
 ("thm:comp(1): lift of the rotation, 80 digits, ten cases","sigma_lift_general.py",[],[(r"on curve \d\.\de-[678]\d \| sigma g = g\^u sigma \d\.\de-[78]\d \| sigma\^N = g\^0 \(non-integrality \d\.\de-[67]\d\) .* a lift of order N exists: True",10)],[r"False"]),
 ("free lifts on C_sym of E55 (numerical fibre labels)","tau_free.py",[],[(r"\(33 of the 55 even k\)",1)],[]),
 ("free lifts, splitting with local degrees, enumeration conventions (exact)","attack3/check3.py",[],[(r"lifts of order 5: 55 ; fixed over infinity: 11 ; fixed over 0: 11 ; both: 0 ; free: 33 ; quotient genus 39",1),(r"E55 +2:split.*5:split.*11:split",1),(r"E68 +2:split.*3:split.*17:split",1),(r"deg33\(a\).*11:inert\(F/F\+ inert, locdeg 5",1),(r"E69.*23:inert\(F/F\+ inert, locdeg 11",1),(r"\(c\)84.*3:inert\(F/F\+ inert, locdeg 3",1),(r"2\*a55 in Lambda: True",1),(r"outside Lambda: 184 \| containing a cancelling pair \(x,-x\), x!=55: 104",1)],[]),
 ("Hodge type, stabilisers, fields, dimensions of the table","weil_cm.py",[],[(r"carrier dimension 80 -> 16",1),(r"carrier dimension 60 -> 12",1),(r"carrier dimension 192 -> 24",1),(r"carrier dimension 220 -> 20",1),(r"carrier dimension 40 -> 8",1)],[r"False"]),
 ("tuples, orbits, fields, certificates (independent, exact)","attack3/check1.py",[],[(r"orbit\+fixed ok=True .*\(=<u>: True\).*-1 in H: False",10)],[r"=<u>: False|-1 in H: True|identity: False|m=\d+: False|G_66: False"]),
 ("arithmetic of all cases (independent, exact)","attack1/arith.py",[],[],[r"FAIL|Traceback"]),
 ("splitting of primes in the CM fields","split_type.py",[],[(r"E68 compressed.*\(2, 'split'\), \(3, 'split'\), \(17, 'split'\)",1)],[]),
 ("split type with parity transfer","split_type2.py",[],[(r"^(E55|E68|E69|degree 33|degree 66|degree 84|degree 39) .*=> split type",7),(r"^degree (78a|78b|126) .*NOT ESTABLISHED",3)],[]),
 ("lattice (non-)membership, exact: E55, E68, E69, degree 33, examples; count 184","attack3/check2.py",[],[(r"a55 +hodge=True in surface lattice: False \| in standard lattice \(surf\+HD\): False \| 2x in std: True",1),(r"deg33 \(a\) +hodge=True in surface lattice: False .* False \| 2x in std: True",1),(r"E69 +hodge=True in surface lattice: False .* False \| 2x in std: True",1),(r"E68 +hodge=True in surface lattice: False .* False \| 2x in std: True",1),(r"\[a55\]-\[2b\]-\[24b\] in surface lattice of degree 110: True",1),(r"\[a68\]-\[3b\]-\[15b\] in surface lattice of degree 204: True",1),(r"outside: 184 distinct multisets: 184",1),(r"unit multiples of a55: True \(number of multiples: 8\)",1),(r"\((b|c|d)\) +hodge=True in surface lattice: True",3)],[]),
 ("degree-110 enumeration, exact membership (second implementation)","referee3/symexact.py",[],[(r"candidates: 1542 .*\(5, False\): 184",1)],[]),
 ("prop:count(a): all 184 congruent to a55 modulo Lambda","paper/congruent184.py",[],[(r"CONGRUENT to a55 mod Lambda: 184 of 184",1)],[]),
 ("certificates of thm:ex through surface classes","paper/certificate.py",[],[(r"identity in G_m verified: True",5)],[r"no certificate|False"]),
 ("certificates incl. [2a] in degree 66; prop:elliptic(a) (independent)","referee3/cert.py",[],[(r"hodge: True identity: True",4),(r"prop elliptic \(a\): True",1),(r"E68 \(a\) with -17\?  True",1)],[r"False"]),
 ("elementary chains for the example tuples","paper/classical_proof.py",[],[(r"^degree \d+ ",14),(r"^degree (33|66|84|39|126|110) ",6),(r"^degree 78 ",2),(r"degree 110 .*chain with complementary pairs: none",1)],[]),
 ("link E55 / threefold piece","paper/e55_link.py",[],[(r"t = 12 ",1)],[]),
 ("link E68 / threefold piece","paper/e55_link.py",["68"],[(r"degree 204: .*lattice of surface classes: \[5, 29, 37, 41, 45, 57, 61, 65\]",1)],[]),
 ("prop:elliptic(c): no curve character, m <= 440, with positive controls; exact minors for the 11-torsion configuration","attack3/check6.py",[],[(r"positive control: curve characters mod 39 .*\(1, 16, 22\)",1),(r"CM type of Q\(sqrt -55\): 0$",8),(r"all five 4x4 minors vanish exactly in Q\(zeta_11\): True",1)],[]),
 ("quartic-field six-tuples: enumeration (free orbit of length 4..6, distinct entries)","weil_quartic.py",["200"],[(r"total tuples: 80 \| distinct \(degree, field\): 15",1)],[]),
 ("thm:end for (a)-(d): End^0(A') = K, exact arithmetic (E55: run  python3 paper/end_exact.py E55 , about 20 min; saved output in paper/out/end_exact_all.txt)","paper/end_exact.py",["(a)","(b)","(c)","(d)"],[(r"^  p = (331|661|991|337|421|673|79|157|313) \| G in Z\[x\] of degree 16, G\(0\) = p\^8: True .*\(1\) irreducible over Q: True \| \(2\) no root-of-unity ratio: certificate prime l = \d+ \(orders up to 1050\) \| \(3\) three-cycle: l = \d+, pattern of G\+ mod l = \[[0-9, ]*3[0-9, ]*\]; resolvent irreducible over K\+: True \| ALL: True",12),(r"\(331, 661, 5, \[2, 2, 6, 6\], \[2, 2, 2, 2, 4, 4\]\)",1),(r"\(331, 661, 7, \[2, 2, 6, 6\], \[2, 2, 2, 2, 4, 4\]\)",1),(r"\(337, 421, 11, \[4, 4, 4, 4\], \[8, 8\]\)",1),(r"\(79, 157, 5, \[8, 8\], \[4, 12\]\)",1),(r"CONCLUSION End\^0\(A'_Qbar\) = K for \((a|b|c|d)\): True",4),(r"SUMMARY End\^0 = K proved in all selected cases: True",1)],[r"ALL: False|: None\)|CONCLUSION.*False"]),
 ("xi_68 carrier: degree-48 Frobenius polynomials from saved histograms, End^0 = K (paper 206, Theorem A)","paper/end6_stage2.py",["409","2857"],[(r"^  p = (409|2857) \| G in Z\[x\] of degree 48, G\(0\) = p\^24: True \| \(1\) irreducible over Q: True \| \(2\) no root-of-unity ratio: certificate prime l = \d+ \(orders up to 9870\) \| \(3\) five-cycle: l = \d+, pattern of G\+ mod l = \[[0-9, ]*5[0-9, ]*\] \| ALL: True",2),(r"\(409, 2857, 7, \[4, 4, 20, 20\], \[4, 4, 4, 4, 16, 16\]\)",1),(r"CONCLUSION End\^0\(A'_Qbar\) = K for xi_68: True",1)],[r"ALL: False"]),
 ("Hodge groups: maximal Frobenius-torus rank, quartic cases (paper 206, Theorem B)","paper/hodge_group.py",["(a)","(b)","(c)","(d)"],[(r"non-constant at every tau: True .* all found: True \| rank of the multiplicative group of Frobenius eigenvalues = 3r\+1 = 7: True",4),(r"SUMMARY maximal rank in all selected cases: True",1)],[r": False"]),
 ("Hodge groups: maximal rank for the xi_68 carrier, 5r+1 = 21 (paper 206, Theorem B)","paper/hodge_group6.py",["409"],[(r"non-constant at every tau: True .* all found: True \| multiplicative rank of the Frobenius eigenvalues = \(n-1\)r\+1 = 21: True",1)],[]),
 ("independent recomputation of the finite steps of rStation paper 180 (xi_55 via a non-diagonal quotient)","paper/check_180.py",[],[(r"conic non-degenerate \(discriminant not identically zero\): True",1),(r"generic fibre: 13200000 \| \|H\| = 13200000",1),(r"P_11\(e\) equals the 11th power sum: True",1)],[r"False"]),
 ("thm:end for E55: saved output of the separate 20-minute run","paper/check_saved_e55.py",[],[(r"conclusion True: True",1)],[]),
 ("rem:genuine, 60 digits: pair products, ratios, traces, irreducibility","attack3/check4.py",[],[(r"^\((a|b|c|d)\) .*any order<=600 [0-9.]+e-0[1-6]",12),(r"^ctl 25 .*any order<=600 [0-9.]+e-(5|6)[0-9]",3),(r"^\((a|b|c|d)\) .*min \|tr_i-tr_j\| [1-9][0-9.]* \| K-rational roots 0, quadratic factors over K 0",12),(r"^\(a\) 33 p=(331|661|991) ",3),(r"^\(b\) 66 p=(331|661|991) ",3),(r"^\(c\) 84 p=(337|421|673) ",3),(r"^\(d\) 39 p=(79|157|313) ",3)],[]),
 ("rem:genuine: discriminants at 300 digits (writes attack1/discs.pkl for the next check)","attack1/disc_probe.py",[],[(r"order of root of unity: \[[1236], [1236], [1236], [1236]\]",15)],[]),
 ("rem:genuine: disc(P_p) in K^+ and disc_p disc_q not a square in K, 300 digits, control disc_p^2","attack1/disc_square.py",[],[(r"^\((a|b|c|d)\) \d+ \| control disc_p\^2: \[True, True, True\] \| disc_p square in K: \[False, False, False\] \| disc_p\*disc_q square in K: \[\(\d+, \d+, False\), \(\d+, \d+, False\), \(\d+, \d+, False\)\]",4)],[]),
 ("rem:genuine: squareness, third implementation (integer recognition of trace and norm, 250 digits)","attack3/check8.py",[],[(r"SUMMARY new exact test: controls all True and all disc_p\*disc_q non-squares in K: True",1)],[]),
 ("rem:genuine: controls of degree 25, 50, 32, 48 do have pairs, 60 digits","attack3/check7.py",[],[(r"^ctl (25|50) p=(101|151|251) .*best over embeddings [0-9.]+e-(5|6)\d",6),(r"^ctl 32 p=(97|193|257) .*best over embeddings [0-9.]+e-(5|6)\d",3),(r"^ctl 48 p=(97|193|241) .*best over embeddings [0-9.]+e-(5|6)\d",3)],[]),
 ("enumeration of quartic-field six-tuples, with and without -1 in H","attack1/sixtuples.py",[],[(r"-1 not in H: \{25: 4, 32: 8, 33: 4, 39: 4, 40: 4, 48: 20, 50: 4, 60: 16, 66: 4, 78: 8, 84: 4\} 80",1)],[]),
 ("rem:genuine: pair products against all orders <= 120","attack1/prod.py",[],[(r"^(33|66) (331|661|991) min dist [0-9.]+e-0[2-5]",6),(r"^84 (337|421|673) min dist [0-9.]+e-0[2-5]",3),(r"^39 (79|157|313) min dist [0-9.]+e-0[2-5]",3)],[]),
 ("rem:genuine: traces not in an imaginary quadratic subfield","referee2/k0test.py",[],[(r"^\d+ \d+ \{",6)],[]),
 ("rem:genuine: Frobenius irreducible over K, no root-of-unity ratios","referee3/irred.py",[],[(r"^(33|66) (331|661|991) trace.*=> irreducible over K",6),(r"^84 (337|421|673) trace.*=> irreducible over K",3),(r"^39 (79|157|313) trace.*=> irreducible over K",3),(r"min over q<=600 of dist\(q\*arg/2pi, Z\): [0-9.]+e-0[4-7]",12)],[]),
 ("rem:genuine: no root-of-unity ratios across embeddings","referee3/k0pow.py",[],[(r"^(33|66) (331|661|991) embedding .*q<=600: \['[0-9.]+e-0[4-6]', '[0-9.]+e-0[4-6]', '[0-9.]+e-0[4-6]'\]",6),(r"^84 (337|421|673) embedding .*q<=600: \['[0-9.]+e-0[4-6]', '[0-9.]+e-0[4-6]', '[0-9.]+e-0[4-6]'\]",3)],[]),
]
ok=True
if not os.path.exists("paper/verify_all.py"): sys.exit("run this from the root of the archive:  python3 paper/verify_all.py")
env=dict(os.environ); env['PYTHONPATH']=os.pathsep.join(['.','attack3','attack1'])
for name,script,args,need,forbid in checks:
    t=time.time()
    r=subprocess.run([sys.executable,script]+args,capture_output=True,text=True,env=env)
    why=[]
    if r.returncode!=0: why.append("exit %d"%r.returncode)
    for pat,k in need:
        c=len(re.findall(pat,r.stdout,re.M))
        if c<k: why.append("pattern %r found %d < %d"%(pat[:40],c,k))
    for pat in forbid:
        if re.search(pat,r.stdout,re.M): why.append("forbidden %r present"%pat)
    ok&=not why
    print("%-4s %-95s %4.0fs %s"%("FAIL" if why else "ok",name,time.time()-t,"; ".join(why)),flush=True)
lean=shutil.which("lean") or os.path.expanduser("~/.elan/bin/lean")
if not os.path.exists(lean): print("Lean 4 not found: the two Lean files below are reported as FAIL for that reason only")
for f in ("lean/EleventhSession.lean","lean/ThirteenthSession.lean"):
    r=subprocess.run([lean,f],capture_output=True,text=True)
    print("%-4s %s"%("ok" if r.returncode==0 else "FAIL",f)); ok&=(r.returncode==0)
print("ALL PASS" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)

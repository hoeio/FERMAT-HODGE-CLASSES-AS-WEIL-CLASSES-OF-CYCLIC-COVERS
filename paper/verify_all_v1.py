#!/usr/bin/env python3
# Runs the checks the paper relies on and prints one line per check.  Run from the project root:  python3 paper/verify_all.py
import subprocess, sys, time
checks=[("explicit map (symbolic) and recovery of the divisor","verify12.py",[]),
        ("exact determinant identity, 39 cases","det_exact.py",[]),
        ("lift of the rotation: E55, degree 33, E68, E69, threefold piece","sigma_lift_general.py",[]),
        ("free lifts on the symmetric curve of E55","tau_free.py",[]),
        ("Weil-type signature and exponent stabilisers","weil_cm.py",[]),
        ("intersection matrix: signatures = Hodge numbers, determinant","twisted_form.py",[]),
        ("splitting of primes in the CM fields","split_type.py",[]),
        ("split type with parity transfer","split_type2.py",[]),
        ("elementary proofs for the example tuples","paper/classical_proof.py",[]),
        ("lattice status of E55 and of the controls","in_lattice12.py",[]),
        ("no Fermat curve character with the CM type of Q(sqrt -55)","no_fermat_curve.py",[]),
        ("quartic-field six-tuples: enumeration","weil_quartic.py",["200"]),
        ("quartic-field six-tuples: lattice, symmetry, eigenvalue pairs","weil_quartic_check.py",[]),
        ("CM test by discriminant classes","cm_test.py",[]),
        ("certificates: example classes through surface classes","paper/certificate.py",[]),
        ("link between E55 and its threefold piece (lattice identity)","paper/e55_link.py",[]),
        ("symmetric Hodge tuples of degree 110 outside the standard lattice","paper/sym_reps_std.py",["110","3"]),
        ("traces are not in an imaginary quadratic subfield (referee script)","referee2/k0test.py",[]),
        ("Frobenius irreducible over K, no root-of-unity ratios (referee script)","referee3/irred.py",[]),
        ("no root-of-unity ratios across embeddings (referee script)","referee3/k0pow.py",[]),
        ("exact lattice membership for the degree-110 enumeration (referee script)","referee3/symexact.py",[])]
ok=True
for name,script,args in checks:
    t=time.time()
    import os
    env=dict(os.environ); env['PYTHONPATH']='.'
    r=subprocess.run([sys.executable,script]+args,capture_output=True,text=True,env=env)
    good=(r.returncode==0)
    ok&=good
    last=[l for l in r.stdout.strip().split("\n") if l.strip()][-1][:110] if r.stdout.strip() else ""
    print("%-4s %-68s %5.0fs | %s"%("ok" if good else "FAIL",name,time.time()-t,last),flush=True)
for f in ("lean/EleventhSession.lean","lean/ThirteenthSession.lean"):
    import os
    r=subprocess.run([os.path.expanduser("~/.elan/bin/lean"),f],capture_output=True,text=True)
    print("%-4s %s"%("ok" if r.returncode==0 else "FAIL",f)); ok&=(r.returncode==0)
sys.exit(0 if ok else 1)

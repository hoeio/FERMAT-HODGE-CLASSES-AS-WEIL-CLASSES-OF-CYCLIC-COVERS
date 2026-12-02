# Checks the saved output of the 20-minute E55 run of paper/end_exact.py (the run itself: python3 paper/end_exact.py E55).
import re,sys
t=open("paper/out/end_exact_all.txt").read(); i=t.index("== E55"); blk=t[i:]
lines=[l for l in blk.split("\n") if re.match(r"  p = (331|661|991) \| G in Z\[x\] of degree 32, G\(0\) = p\^16: True .*\(1\) irreducible over Q: True \| \(2\) no root-of-unity ratio: certificate prime l = \d+ \(orders up to 4620\) \| \(3\) three-cycle: l = \d+, pattern of G\+ mod l = \[[0-9, ]*3[0-9, ]*\].*ALL: True",l)]
ok=len(lines)==3 and "(331, 661, 7, [8, 8, 8, 8], [4, 4, 4, 4, 8, 8])" in blk and "CONCLUSION End^0(A'_Qbar) = K for E55: True" in blk
print("saved E55 run: three primes with ALL True, certificate (331, 661, 7, [8,8,8,8], [4,4,4,4,8,8]), conclusion True:",ok); sys.exit(0 if ok else 1)

import sys,collections
sys.argv=['x','110','3']
src=open('paper/sym_reps_std.py').read()
# record every Hodge candidate with exact membership
src=src.replace("                    st,frac=status(a)","                    exact=L.contains(V(list(a))); cand.append((len(H),n,exact)); st,frac=status(a)\n                    assert (st=='span' and abs(frac-0.5)<1e-3)==(not exact),a")
cand=[]
exec(src)
print("candidates:",len(cand),collections.Counter((h,ex) for h,n,ex in cand))

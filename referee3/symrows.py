import sys,collections
sys.argv=['x','110','3']
src=open('paper/sym_reps_std.py').read()
exec(src)
print(collections.Counter((n,h) for deg,n,h,u,a in rows))
for r in rows:
    if r[1]==4: print(r)
# how many candidate Hodge orbit-union tuples have status other than span/0.5 or span/0?

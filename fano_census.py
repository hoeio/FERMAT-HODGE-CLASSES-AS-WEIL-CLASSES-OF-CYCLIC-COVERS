# Run the Fano-index LP on every orbit of the m <= 100 census and tabulate against earlier status.
import re, ast
from collections import Counter
import fano_lp as f
c=Counter(); out=open('fano_census.txt','w')
for l in open('orbits3.txt'):
    m=int(l.split()[0]); a=ast.literal_eval(re.search(r'\(.*?\)',l).group()); n=int(re.search(r'multisets=(\d+)',l).group(1)); st=l.split()[8]
    s,cols,y=f.solve(a,m,8)
    c[(st,s>1)]+=1
    out.write(f"{m} {a} {st} sumq={s} {'FANO' if s>1 else ''}\n"); out.flush()
for k,v in sorted(c.items()): print(k,v)

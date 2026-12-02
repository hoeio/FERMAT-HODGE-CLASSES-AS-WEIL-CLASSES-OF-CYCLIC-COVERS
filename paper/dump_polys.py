# Writes the integer coefficient lists of the Frobenius polynomials G_p used in the paper (highest degree first).
import sys; sys.path.insert(0,'paper'); import end_exact as EE
cases=[("(a)",33,(1,4,16,31,25,22),(331,661,991)),("(b)",66,(1,25,31,49,37,55),(331,661,991)),("(c)",84,(1,79,25,43,37,67),(337,421,673)),("(d)",39,(1,29,22,14,16,35),(79,157,313)),("E55",110,(1,31,71,81,91,55),(331,661,991))]
for name,m,a,ps in cases:
    for p in ps:
        G,_,_=EE.frobenius(m,a,p); print(name,"m=%d"%m,"p=%d"%p,"G_p =",[int(c) for c in G.all_coeffs()],flush=True)

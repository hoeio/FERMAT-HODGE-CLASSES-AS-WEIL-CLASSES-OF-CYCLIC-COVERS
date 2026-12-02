/* Histogram of the exponents of chi(N(f(x))) over F_{p^3} = F_p[theta]/(theta^3 - s), s a non-cube, for f = prod (t - c_j)^{a_j}.
   Usage: count3 p m s npts c_1..c_n a_1..a_n g x1_from x1_to     (g a primitive root mod p; chi(g) = zeta_m)
   Prints m integers: number of x with sum_j a_j * ind(N(x - c_j)) = e (mod m), over x1 in [x1_from, x1_to), all x0, x2.
   Points with some N(x - c_j) = 0 are skipped (they are the branch points themselves). */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc,char**argv){
  u64 p=atoll(argv[1]); int m=atoi(argv[2]); u64 s=atoll(argv[3]); int n=atoi(argv[4]);
  u64 c[32]; int a[32]; for(int j=0;j<n;j++){c[j]=atoll(argv[5+j]); a[j]=atoi(argv[5+n+j]);}
  u64 g=atoll(argv[5+2*n]); u64 x1a=atoll(argv[6+2*n]), x1b=atoll(argv[7+2*n]);
  int *ind=malloc(sizeof(int)*p); u64 v=1; for(u64 k=0;k<p-1;k++){ind[v]=(int)(k%m); v=v*g%p;} ind[0]=-1;
  u64 *cube=malloc(sizeof(u64)*p); for(u64 y=0;y<p;y++) cube[y]=y*y%p*y%p;
  u64 *hist=calloc(m,sizeof(u64)); u64 s2=s*s%p;
  for(u64 x1=x1a;x1<x1b;x1++) for(u64 x2=0;x2<p;x2++){
    u64 T=(s*cube[x1]+s2*cube[x2])%p, U=3*s%p*x1%p*x2%p;
    for(u64 x0=0;x0<p;x0++){
      int e=0, ok=1;
      for(int j=0;j<n;j++){
        u64 y=x0>=c[j]?x0-c[j]:x0+p-c[j];
        u64 N=(cube[y]+T+(p-U)*y)%p;
        int i=ind[N]; if(i<0){ok=0;break;} e+=a[j]*i;
      }
      if(ok) hist[e%m]++;
    }
  }
  for(int e=0;e<m;e++) printf("%llu\n",hist[e]);
  return 0;
}

// Hodge classes on the Fermat fourfold x0^m+...+x5^m=0, via Shioda's character description.
// A character a=(a0..a5), ai in Z/m \ {0}, sum=0, carries a Hodge class iff
//   sum_i <t*ai/m> = 3 for every unit t.
// "Explained" = algebraic by Shioda's inductive structure + Lefschetz (1,1) on surfaces:
//   (P) contains a pair summing to 0            (comes from X^0 x X^2)
//   (T0) splits into two triples each summing 0 (comes from curve x curve)
//   (T1) splits into triples with sums -b,+b and both completions (triple,b),(triple,-b)
//        are Hodge on the Fermat surface        (product of divisors on X^2 x X^2)
// Everything else is "unexplained": the frontier where Hodge is not settled by these tools.
#include <stdio.h>
#include <stdlib.h>
static int m, U[512], nu;
static int gcd(int a,int b){return b?gcd(b,a%b):a;}
static int hodge(const int*a,int n,int w){ // weight w for all units
  for(int k=0;k<nu;k++){int s=0;for(int i=0;i<n;i++)s+=(U[k]*a[i])%m; if(s!=w*m)return 0;}
  return 1;}
static int explained(const int*a){
  for(int i=0;i<6;i++)for(int j=i+1;j<6;j++) if((a[i]+a[j])%m==0) return 1;
  for(int i=1;i<6;i++)for(int j=i+1;j<6;j++){ // triple containing a[0]
    int b[4]={a[0],a[i],a[j],0},c[4],n=0;
    for(int k=1;k<6;k++) if(k!=i&&k!=j) c[n++]=a[k];
    int s=(b[0]+b[1]+b[2])%m;
    if(s==0) return 2;
    b[3]=m-s; c[3]=s;
    if(hodge(b,4,2)&&hodge(c,4,2)) return 3;
  }
  return 0;}
static int hd5(const int*a){ // Hasse-Davenport shape (x,x+d,..,x+4d,-5x), d=m/5
  if(m%5) return 0; int d=m/5;
  for(int i=0;i<6;i++){int ok=1,x=-1;
    for(int k=0;k<6;k++){if(k==i)continue; if(x<0)x=a[k]; else if((a[k]-x)%d||a[k]==x&&0)ok=0;}
    for(int k=0;k<6;k++)for(int l=k+1;l<6;l++)if(k!=i&&l!=i&&a[k]==a[l])ok=0;
    if(ok&&(a[i]+5*x)%m==0)return 1;}
  return 0;}
static long perms(const int*a){long p=720;int r=1;for(int i=1;i<6;i++){if(a[i]==a[i-1]){r++;p/=r;}else r=1;}return p;}
int main(int argc,char**argv){
  int lo=atoi(argv[1]),hi=atoi(argv[2]); FILE*dump=argc>3?fopen(argv[3],"w"):0; FILE*dump2=argc>4?fopen(argv[4],"w"):0;
  printf("m, hodge_dim(primitive), unexplained_dim, unexplained_multisets, of_which_HasseDavenport5, examples\n");
  for(m=lo;m<=hi;m++){
    nu=0;for(int t=1;t<m;t++)if(gcd(t,m)==1)U[nu++]=t;
    long tot=0,bad=0,badms=0,nhd=0;int ex[3][6],nex=0;int a[6];
    for(a[0]=1;a[0]<m;a[0]++)for(a[1]=a[0];a[1]<m;a[1]++)for(a[2]=a[1];a[2]<m;a[2]++)
    for(a[3]=a[2];a[3]<m;a[3]++)for(a[4]=a[3];a[4]<m;a[4]++){
      int s=a[0]+a[1]+a[2]+a[3]+a[4]; a[5]=3*m-s; // weight-3 at t=1 forces this
      if(a[5]<a[4]||a[5]>=m) continue;
      if(!hodge(a,6,3)) continue;
      long p=perms(a); tot+=p;
      int ec=explained(a); if(dump2&&ec!=1){fprintf(dump2,"%d",m);for(int i=0;i<6;i++)fprintf(dump2," %d",a[i]);fprintf(dump2," %d\n",ec);}
      if(!ec){bad+=p;badms++;nhd+=hd5(a);if(dump){fprintf(dump,"%d",m);for(int i=0;i<6;i++)fprintf(dump," %d",a[i]);fprintf(dump," %d\n",hd5(a));}if(nex<3){for(int i=0;i<6;i++)ex[nex][i]=a[i];nex++;}}
    }
    printf("%d, %ld, %ld, %ld, %ld",m,tot,bad,badms,nhd);
    for(int e=0;e<nex;e++){printf(", (");for(int i=0;i<6;i++)printf("%d%s",ex[e][i],i<5?" ":")");}
    printf("\n");fflush(stdout);
  }
}

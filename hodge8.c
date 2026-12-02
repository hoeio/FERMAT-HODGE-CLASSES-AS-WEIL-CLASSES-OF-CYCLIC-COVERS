// All Hodge 8-tuples (sixfold classes) of degree m without a zero-sum pair, as non-increasing tuples.
#include <stdio.h>
#include <stdlib.h>
static int m,U[512],nu;
static int gcd(int a,int b){return b?gcd(b,a%b):a;}
int main(int c,char**v){ m=atoi(v[1]); for(int t=1;t<m;t++)if(gcd(t,m)==1)U[nu++]=t;
  int a[8]; long n=0;
  for(a[0]=1;a[0]<m;a[0]++)for(a[1]=1;a[1]<=a[0];a[1]++)for(a[2]=1;a[2]<=a[1];a[2]++)for(a[3]=1;a[3]<=a[2];a[3]++)
  for(a[4]=1;a[4]<=a[3];a[4]++)for(a[5]=1;a[5]<=a[4];a[5]++)for(a[6]=1;a[6]<=a[5];a[6]++){
    int s=a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]; a[7]=4*m-s; if(a[7]<1||a[7]>a[6])continue;
    int ok=1; for(int k=1;k<nu&&ok;k++){int w=0;for(int i=0;i<8;i++)w+=(U[k]*a[i])%m; if(w!=4*m)ok=0;}
    if(!ok)continue;
    int pr=0; for(int i=0;i<8&&!pr;i++)for(int j=i+1;j<8;j++)if(a[i]+a[j]==m){pr=1;break;}
    if(pr)continue;
    for(int i=0;i<8;i++)printf("%d ",a[i]); printf("\n"); n++; }
  fprintf(stderr,"%ld\n",n); return 0; }

// level-one 7-tuples of degree m: sorted a1<=...<=a7, sum = 0 mod m, weights in {3,4} at every unit.
#include <stdio.h>
#include <stdlib.h>
int g(int a,int b){return b?g(b,a%b):a;}
int main(int argc,char**argv){int m=atoi(argv[1]);int U[512],nu=0;for(int t=1;t<m;t++)if(g(t,m)==1)U[nu++]=t;
 static int T[512][512];for(int i=0;i<nu;i++)for(int x=0;x<m;x++)T[i][x]=(U[i]*x)%m;
 int a[7];
 for(a[0]=1;a[0]<m;a[0]++)for(a[1]=a[0];a[1]<m;a[1]++)for(a[2]=a[1];a[2]<m;a[2]++)for(a[3]=a[2];a[3]<m;a[3]++)
 for(a[4]=a[3];a[4]<m;a[4]++)for(a[5]=a[4];a[5]<m;a[5]++){
  int s=a[0]+a[1]+a[2]+a[3]+a[4]+a[5];a[6]=(m-s%m)%m;if(a[6]<a[5]||a[6]==0)continue;
  int ok=1;for(int i=0;i<nu&&ok;i++){int w=0;for(int k=0;k<7;k++)w+=T[i][a[k]];w/=m;if(w!=3&&w!=4)ok=0;}
  if(ok)printf("%d %d %d %d %d %d %d\n",a[0],a[1],a[2],a[3],a[4],a[5],a[6]);}
 return 0;}

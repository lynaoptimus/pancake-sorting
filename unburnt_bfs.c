/* BFS complet sur le graphe des crepes (n <= 11) avec histogramme (d, b). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char u8; typedef unsigned int u32; typedef unsigned long long u64;
static int n; static u64 fact[16];
static u32 rank_perm(const int *p){ u64 r=0; for(int i=0;i<n;i++){int c=0; for(int j=i+1;j<n;j++) if(p[j]<p[i]) c++; r+=c*fact[n-1-i];} return (u32)r; }
static void unrank_perm(u32 r,int *p){ int used[16]={0};
  for(int i=0;i<n;i++){u64 f=fact[n-1-i]; int c=(int)(r/f); r%=f; int v=0; for(;;v++){ if(!used[v]){ if(c==0) break; c--; } } p[i]=v; used[v]=1;}}
static int breakpoints(const int *p){ int b=0; for(int i=0;i<n;i++){ int a=p[i], c=(i+1<n)?p[i+1]:n; int df=a-c; if(df<0) df=-df; if(df!=1) b++; } return b; }
int main(int argc,char**argv){
  n=atoi(argv[1]); fact[0]=1; for(int i=1;i<16;i++) fact[i]=fact[i-1]*i;
  u64 N=fact[n]; u8 *dist=malloc(N); memset(dist,255,N); u32 *q=malloc(N*sizeof(u32)); u64 head=0,tail=0;
  int p[16]; for(int i=0;i<n;i++) p[i]=i; u32 s=rank_perm(p); dist[s]=0; q[tail++]=s;
  static long long hist[32][16]; int maxd=0;
  while(head<tail){
    u32 u=q[head++]; unrank_perm(u,p); int d=dist[u];
    hist[d][breakpoints(p)]++; if(d>maxd) maxd=d;
    for(int k=2;k<=n;k++){ int pp[16]; for(int i=0;i<n;i++) pp[i]=p[i];
      for(int i=0;i<k;i++) pp[i]=p[k-1-i];
      u32 v=rank_perm(pp); if(dist[v]==255){dist[v]=d+1; q[tail++]=v;} } }
  printf("n=%d reached=%llu/%llu diameter=%d\nlevels:",n,(unsigned long long)tail,(unsigned long long)N,maxd);
  for(int d=0;d<=maxd;d++){ long long t=0; for(int b=0;b<16;b++) t+=hist[d][b]; printf(" %lld",t);} printf("\n");
  long long gap[32]={0}, bc[16]={0};
  for(int d=0;d<=maxd;d++) for(int b=0;b<16;b++){ if(hist[d][b]){ gap[d-b]+=hist[d][b]; bc[b]+=hist[d][b]; } }
  printf("gap histogram:"); for(int g=0;g<32;g++) if(gap[g]) printf(" g%d=%lld",g,gap[g]); printf("\n");
  printf("b histogram:"); for(int b=0;b<16;b++) if(bc[b]) printf(" b%d=%lld",b,bc[b]); printf("\n");
  return 0; }

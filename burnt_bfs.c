/* BFS sur le graphe des crepes brulees (permutations signees), n <= 9 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char u8; typedef unsigned int u32; typedef unsigned long long u64;
static int n; static u64 fact[16];
static u64 rank_perm(const int *p){ /* Lehmer */
  u64 r=0; for(int i=0;i<n;i++){int c=0; for(int j=i+1;j<n;j++) if(p[j]<p[i]) c++; r+=c*fact[n-1-i];} return r;}
static void unrank_perm(u64 r,int *p){
  int used[16]={0};
  for(int i=0;i<n;i++){u64 f=fact[n-1-i]; int c=(int)(r/f); r%=f;
    int v=0; for(;;v++){ if(!used[v]){ if(c==0) break; c--; } } p[i]=v; used[v]=1;}}
int main(int argc,char**argv){
  n=atoi(argv[1]); fact[0]=1; for(int i=1;i<16;i++) fact[i]=fact[i-1]*i;
  u64 N=fact[n]<<n; u8 *dist=malloc(N); memset(dist,255,N);
  u32 *q=malloc(N*sizeof(u32)); u64 head=0,tail=0;
  int p[16], s[16]; for(int i=0;i<n;i++){p[i]=i; s[i]=0;}
  u64 start=(rank_perm(p)<<n)|0; dist[start]=0; q[tail++]=(u32)start;
  long long cnt[64]={0}; int maxd=0;
  while(head<tail){
    u32 u=q[head++]; u64 r=u>>n; unsigned mask=u&((1u<<n)-1);
    unrank_perm(r,p); for(int i=0;i<n;i++) s[i]=(mask>>i)&1;
    int d=dist[u]; cnt[d]++; if(d>maxd) maxd=d;
    for(int k=1;k<=n;k++){
      int pp[16], ss[16];
      for(int i=0;i<n;i++){pp[i]=p[i]; ss[i]=s[i];}
      for(int i=0;i<k;i++){pp[i]=p[k-1-i]; ss[i]=1-s[k-1-i];}
      unsigned m2=0; for(int i=0;i<n;i++) m2|=((unsigned)ss[i])<<i;
      u64 v=(rank_perm(pp)<<n)|m2;
      if(dist[v]==255){dist[v]=d+1; q[tail++]=(u32)v;}
    }
  }
  printf("n=%d etats=%llu atteints=%llu diametre=%d niveaux:",n,(unsigned long long)N,(unsigned long long)tail,maxd);
  for(int d=0;d<=maxd;d++) printf(" %lld",cnt[d]); printf("\n"); return 0; }

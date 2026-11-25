/* Checker A kernel: exact integer evaluation of
 *   N = sum_{i,j,k,l in [m]} ( R_ij R_ik R_il R_jk R_jl R_kl + B_ij B_ik B_il B_jk B_jl B_kl ),  B = D - R,
 * for a symmetric integer matrix R with 0 <= R <= D = 2^20, using a list of block permutations.
 * No floating point anywhere. Symmetry is used only after it is verified:
 *   1. each supplied permutation g is checked to satisfy R[g(i)][g(j)] == R[i][j] for ALL i, j;
 *   2. block orbits come from union-find over these permutations; one representative i per orbit;
 *   3. for a representative i, Schreier generators of the stabiliser of i (products of the verified
 *      permutations, each checked to fix i) give orbits of j; one representative j per orbit.
 * Then N = sum_{rep i} |orbit(i)| * sum_{rep j} |orbit_i(j)| * [ R_ij S^R_ij + B_ij S^B_ij ],
 *   S^X_ij = sum_{k,l} X_ik X_jk X_il X_jl X_kl   (exact, unsigned 128-bit; bound 2^124).
 * Input (binary, little endian uint32): m, D, ngens, R[m*m], gens[ngens*m].
 * Output: one line per (rep i, colour): i orbitsize c t3 t2 t1 t0 as hex of 128-bit slots, where the
 * partial sum is sum_t slot_t * 2^(32 t).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static uint32_t m, D, ng;
static uint32_t *R, *G;
static int *par;
static int find(int x){ while(par[x]!=x){ par[x]=par[par[x]]; x=par[x]; } return x; }
static void die(const char*s){ fprintf(stderr,"FAIL: %s\n",s); exit(2); }
static void pr128(u128 x){ printf(" %016llx%016llx",(unsigned long long)(x>>64),(unsigned long long)x); }

int main(int argc,char**argv){
  if(argc<2) die("usage");
  FILE*f=fopen(argv[1],"rb"); if(!f) die("open");
  uint32_t h[3]; if(fread(h,4,3,f)!=3) die("hdr"); m=h[0]; D=h[1]; ng=h[2];
  if(D!=(1u<<20)) die("D must be 2^20"); if(m>4096) die("m too large for the overflow bounds");
  R=malloc((size_t)m*m*4); G=malloc((size_t)(ng?ng:1)*m*4);
  if(fread(R,4,(size_t)m*m,f)!=(size_t)m*m) die("R"); if(fread(G,4,(size_t)ng*m,f)!=(size_t)ng*m) die("G");
  fclose(f);
  for(uint32_t i=0;i<m;i++) for(uint32_t j=0;j<m;j++){ if(R[(size_t)i*m+j]>D) die("range"); if(R[(size_t)i*m+j]!=R[(size_t)j*m+i]) die("symmetry"); }
  /* 1. verify permutations and automorphism property */
  char*seen=malloc(m);
  for(uint32_t g=0;g<ng;g++){ uint32_t*p=G+(size_t)g*m; memset(seen,0,m);
    for(uint32_t i=0;i<m;i++){ if(p[i]>=m||seen[p[i]]) die("not a permutation"); seen[p[i]]=1; }
    for(uint32_t i=0;i<m;i++) for(uint32_t j=0;j<m;j++) if(R[(size_t)p[i]*m+p[j]]!=R[(size_t)i*m+j]) die("not an automorphism"); }
  fprintf(stderr,"verified %u automorphisms\n",ng);
  /* 2. block orbits */
  par=malloc(m*sizeof(int)); for(uint32_t i=0;i<m;i++) par[i]=i;
  for(uint32_t g=0;g<ng;g++) for(uint32_t i=0;i<m;i++){ int a=find(i),b=find(G[(size_t)g*m+i]); if(a!=b){ if(a<b) par[b]=a; else par[a]=b; } }
  int*borb=malloc(m*sizeof(int)); int*bsize=calloc(m,sizeof(int));
  for(uint32_t i=0;i<m;i++){ borb[i]=find(i); bsize[borb[i]]++; }
  uint32_t *B=malloc((size_t)m*m*4); for(size_t t=0;t<(size_t)m*m;t++) B[t]=D-R[t];
  uint32_t*tr=malloc((size_t)m*m*4);   /* transversal: tr[y] = permutation mapping rep -> y */
  char*have=malloc(m); int*queue=malloc(m*sizeof(int)); uint32_t*inv=malloc(m*4), *s=malloc(m*4);
  int*jpar=malloc(m*sizeof(int)); int*jsize=malloc(m*sizeof(int)); int*jreps=malloc(m*sizeof(int));
  long nrep=0, npairs=0;
  for(uint32_t i=0;i<m;i++){ if(borb[i]!=(int)i) continue; nrep++;
    /* 3. stabiliser orbits via Schreier generators */
    memset(have,0,m); for(uint32_t x=0;x<m;x++) tr[(size_t)i*m+x]=x; have[i]=1; int qh=0,qt=0; queue[qt++]=i;
    for(uint32_t j=0;j<m;j++) jpar[j]=j;
    while(qh<qt){ int x=queue[qh++];
      for(uint32_t g=0;g<ng;g++){ uint32_t*p=G+(size_t)g*m; uint32_t y=p[x];
        if(!have[y]){ have[y]=1; for(uint32_t z=0;z<m;z++) tr[(size_t)y*m+z]=p[tr[(size_t)x*m+z]]; queue[qt++]=y; }
        else { for(uint32_t z=0;z<m;z++) inv[tr[(size_t)y*m+z]]=z;
          for(uint32_t z=0;z<m;z++) s[z]=inv[p[tr[(size_t)x*m+z]]];
          if(s[i]!=i) die("schreier generator does not fix i");
          for(uint32_t z=0;z<m;z++){ int a=z,b=s[z]; while(jpar[a]!=a){jpar[a]=jpar[jpar[a]];a=jpar[a];} while(jpar[b]!=b){jpar[b]=jpar[jpar[b]];b=jpar[b];}
            if(a!=b){ if(a<b) jpar[b]=a; else jpar[a]=b; } } } } }
    if(qt!=bsize[i]) die("orbit size mismatch");
    memset(jsize,0,m*sizeof(int)); int nj=0;
    for(uint32_t j=0;j<m;j++){ int a=j; while(jpar[a]!=a) a=jpar[a]; jsize[a]++; }
    for(uint32_t j=0;j<m;j++) if(jpar[j]==(int)j && jsize[j]>0) jreps[nj++]=j;
    { long tot=0; for(int t=0;t<nj;t++) tot+=jsize[jreps[t]]; if(tot!=(long)m) die("stab orbit count"); }
    npairs+=nj;
    for(int c=0;c<2;c++){ const uint32_t*X=c?B:R; const uint32_t*Xi=X+(size_t)i*m;
      u128 acc0=0,acc1=0,acc2=0,acc3=0;
      #pragma omp parallel
      { uint32_t*idx=malloc(m*4), *vlo=malloc(m*4), *vhi=malloc(m*4); uint64_t*vv=malloc(m*8);
        u128 a0=0,a1=0,a2=0,a3=0;
        #pragma omp for schedule(dynamic,4)
        for(int t=0;t<nj;t++){ int j=jreps[t]; uint64_t xij=Xi[j]; if(!xij) continue;
          const uint32_t*Xj=X+(size_t)j*m; int n=0;
          for(uint32_t k=0;k<m;k++){ uint64_t v=(uint64_t)Xi[k]*Xj[k]; if(v){ idx[n]=k; vv[n]=v; vlo[n]=(uint32_t)(v&0xFFFFF); vhi[n]=(uint32_t)(v>>20); n++; } }
          u128 S=0;
          for(int a=0;a<n;a++){ const uint32_t*Xk=X+(size_t)idx[a]*m; uint64_t ulo=0,uhi=0;   /* each < 3840*2^40 < 2^52 */
            for(int b=0;b<n;b++){ uint64_t x=Xk[idx[b]]; ulo+=x*vlo[b]; uhi+=x*vhi[b]; }
            S+=(u128)vv[a]*(((u128)uhi<<20)+ulo); }              /* S < 3840 * 2^40 * 2^72 < 2^124 */
          uint64_t coef=xij*(uint64_t)jsize[j];                    /* < 2^20 * 3840 < 2^32 */
          a0+=(u128)(uint32_t)(S)*coef; a1+=(u128)(uint32_t)(S>>32)*coef; a2+=(u128)(uint32_t)(S>>64)*coef; a3+=(u128)(uint32_t)(S>>96)*coef; }
        #pragma omp critical
        { acc0+=a0; acc1+=a1; acc2+=a2; acc3+=a3; }
        free(idx);free(vlo);free(vhi);free(vv); }
      printf("%u %d %d",i,bsize[i],c); pr128(acc3); pr128(acc2); pr128(acc1); pr128(acc0); printf("\n"); fflush(stdout); }
  }
  fprintf(stderr,"block orbit reps %ld, (i,j) orbit reps %ld\n",nrep,npairs);
  printf("END %ld %ld\n",nrep,npairs);
  return 0; }

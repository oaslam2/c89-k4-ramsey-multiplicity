// q(i,j) = sum_{k,l} A_ik A_jk A_il A_jl A_kl  for colour matrix A (uint32 entries <= 2^20), exact in u128
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define N 3840
typedef unsigned __int128 u128;
static uint32_t A[2][N][N];
static uint64_t vlo[N], vhi[N], v[N]; static int idx[N];
static uint32_t rowc[N];
int main(int argc,char**argv){
  FILE*f=fopen("R.bin","rb"); if(fread(A[0],4,(size_t)N*N,f)!=(size_t)N*N) return 1; fclose(f);
  for(int i=0;i<N;i++)for(int j=0;j<N;j++) A[1][i][j]= (i==j)? (1u<<20) : (1u<<20)-A[0][i][j];
  int mode=atoi(argv[1]); // 0: sparse per rep (all j); 1: dense naive for pairs
  FILE*in=fopen(argv[2],"r"); FILE*out=fopen(argv[3],"wb");
  int i,j;
  if(mode==0){
    while(fscanf(in,"%d",&i)==1){
      for(int c=0;c<2;c++) for(j=0;j<N;j++){
        uint32_t (*M)[N]=A[c]; int s=0;
        for(int k=0;k<N;k++){ uint64_t x=(uint64_t)M[i][k]*M[j][k]; if(x){ idx[s]=k; v[s]=x; vlo[s]=x&0xFFFFF; vhi[s]=x>>20; s++; } }
        u128 acc=0;
        for(int a=0;a<s;a++){
          uint32_t*row=M[idx[a]]; for(int b=0;b<s;b++) rowc[b]=row[idx[b]];
          uint64_t lo=0,hi=0;
          for(int b=0;b<s;b++){ lo+=rowc[b]*vlo[b]; hi+=rowc[b]*vhi[b]; }
          u128 w=((u128)hi<<20)+lo; acc+=w*v[a];
        }
        uint64_t o[2]={(uint64_t)acc,(uint64_t)(acc>>64)}; fwrite(o,8,2,out);
      }
      fflush(out);
    }
  } else {
    while(fscanf(in,"%d %d",&i,&j)==2){
      for(int c=0;c<2;c++){
        u128 acc=0;
        for(int k=0;k<N;k++){ u128 vk=(u128)A[c][i][k]*A[c][j][k]; u128 w=0;
          for(int l=0;l<N;l++) w+=(u128)A[c][i][l]*A[c][j][l]*A[c][k][l];
          acc+=vk*w; }
        uint64_t o[2]={(uint64_t)acc,(uint64_t)(acc>>64)}; fwrite(o,8,2,out);
      }
    }
  }
  fclose(out); return 0;
}

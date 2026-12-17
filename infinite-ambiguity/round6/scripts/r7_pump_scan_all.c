/* r7_pump: exhaustive scan of pumping decompositions of T-words.
   T = {1 y 0 y}.  w = alpha beta gamma delta eps, cuts 0<=a<=b<=c<=e<=n.
   pumped_i = alpha beta^i gamma delta^i eps, i in {0,2,3}.
   Report: which (w,cuts,i) give a proper power; min span (e-a), min |beta|+|delta|.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int isprop(const unsigned char *s, int L){
    if(L<2) return 0;
    for(int P=1;P*2<=L;P++){
        if(L%P) continue;
        int ok=1;
        for(int j=P;j<L;j++) if(s[j]!=s[j-P]){ok=0;break;}
        if(ok) return L/P;
    }
    return 0;
}

int main(int argc,char**argv){
    int n=atoi(argv[1]);
    int verbose = argc>2?atoi(argv[2]):0;
    int h=n/2;
    unsigned char w[256], r[1024];
    long long total=0, hits=0;
    int minspan=1<<30, mind=1<<30;
    int bs_a=0,bs_b=0,bs_c=0,bs_e=0,bs_i=0; long bs_y=0;
    int bd_a=0,bd_b=0,bd_c=0,bd_e=0,bd_i=0; long bd_y=0;
    /* histogram of (span, i) for hits ; and of q */
    int qmax=64; long long qcnt[64]; memset(qcnt,0,sizeof(qcnt));
    long long spanhist[256]; memset(spanhist,0,sizeof(spanhist));
    long long nY = 1LL<<(h-1);
    int ivals[3]={0,2,3};
    for(long long Y=0;Y<nY;Y++){
        w[0]=1; w[h]=0;
        for(int j=1;j<h;j++){ w[j]=(Y>>(j-1))&1; w[h+j]=w[j]; }
        for(int a=0;a<=n;a++)for(int b=a;b<=n;b++)for(int c=b;c<=n;c++)for(int e=c;e<=n;e++){
            int lb=b-a, ld=e-c;
            if(lb+ld==0) continue;
            for(int t=0;t<3;t++){
                int i=ivals[t];
                int L=a+(c-b)+(n-e)+i*lb+i*ld;
                if(L<2) continue;
                if(L>1000) continue;
                int p=0;
                for(int j=0;j<a;j++) r[p++]=w[j];
                for(int k=0;k<i;k++) for(int j=a;j<b;j++) r[p++]=w[j];
                for(int j=b;j<c;j++) r[p++]=w[j];
                for(int k=0;k<i;k++) for(int j=c;j<e;j++) r[p++]=w[j];
                for(int j=e;j<n;j++) r[p++]=w[j];
                total++;
                int q=isprop(r,p);
                if(q){
                    hits++;
                    if(q<qmax) qcnt[q]++;
                    int span=e-a; if(span<256) spanhist[span]++;
                    if(span<minspan){minspan=span;bs_a=a;bs_b=b;bs_c=c;bs_e=e;bs_i=i;bs_y=Y;}
                    if(lb+ld<mind){mind=lb+ld;bd_a=a;bd_b=b;bd_c=c;bd_e=e;bd_i=i;bd_y=Y;}
                }
            }
        }
    }
    printf("n=%d  tested=%lld  hits=%lld  minspan=%d  min|b|+|d|=%d\n",n,total,hits,
           hits?minspan:-1, hits?mind:-1);
    if(hits){
        printf("  minspan witness: Y=%ld cuts=(%d,%d,%d,%d) i=%d  span=%d\n",bs_y,bs_a,bs_b,bs_c,bs_e,bs_i,minspan);
        printf("  mind    witness: Y=%ld cuts=(%d,%d,%d,%d) i=%d  d=%d\n",bd_y,bd_a,bd_b,bd_c,bd_e,bd_i,mind);
        printf("  q hist:"); for(int q=2;q<qmax;q++) if(qcnt[q]) printf(" %d:%lld",q,qcnt[q]); printf("\n");
        if(verbose){ printf("  span hist:"); for(int s=0;s<256;s++) if(spanhist[s]) printf(" %d:%lld",s,spanhist[s]); printf("\n"); }
    }
    return 0;
}

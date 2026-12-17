/* r7_pump scan3:
   (A) verify Prop S: for every y starting with 1 and ending with 0, the decomposition
       alpha=w[0,h+1) beta=w[h+1,h+2) gamma=w[h+2,n-1) delta=w[n-1,n) eps=empty
       gives alpha beta^2 gamma delta^2 eps = (1y0)^2.
   (B) linear-grammar regime: |alpha beta| <= p and |delta eps| <= p; which T-words have a
       pump (i in 0,2..IMAX) landing on a proper power?
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int primlen(const unsigned char*s,int L){
    for(int P=1;P<=L;P++){ if(L%P)continue; int ok=1;
        for(int j=P;j<L;j++) if(s[j]!=s[j-P]){ok=0;break;} if(ok)return P;} return L;}

int main(int argc,char**argv){
    int n=atoi(argv[1]); int p=atoi(argv[2]); int IMAX=argc>3?atoi(argv[3]):6;
    int h=n/2; unsigned char w[300], r[4000];
    long long nY=1LL<<(h-1);
    /* (A) */
    long long tested=0,bad=0;
    for(long long Y=0;Y<nY;Y++){
        w[0]=1;w[h]=0; for(int j=1;j<h;j++){w[j]=(Y>>(j-1))&1;w[h+j]=w[j];}
        if(w[1]!=1||w[h-1]!=0) continue;            /* y starts 1, ends 0 */
        tested++;
        int q=0; /* build alpha beta^2 gamma delta^2 */
        for(int j=0;j<=h;j++) r[q++]=w[j];
        r[q++]=w[h+1]; for(int j=h+1;j<n-1;j++) r[q++]=w[j];
        r[q++]=w[n-1]; r[q++]=w[n-1];
        int P=primlen(r,q);
        if(!(P==q/2 && q%2==0)) bad++;
    }
    printf("(A) n=%d  y in 1*0 count=%lld   failures=%lld\n",n,tested,bad);
    /* (B) */
    long long good=0, wgood=0; int shown=0;
    for(long long Y=0;Y<nY;Y++){
        w[0]=1;w[h]=0; for(int j=1;j<h;j++){w[j]=(Y>>(j-1))&1;w[h+j]=w[j];}
        int any=0;
        for(int a=0;a<=p;a++)for(int b=a;b<=p;b++)for(int c=n-p;c<=n;c++)for(int e=c;e<=n;e++){
            if(c<b) continue; int lb=b-a, ld=e-c; if(lb+ld==0) continue;
            for(int i=0;i<=IMAX;i++){ if(i==1)continue;
                int L=0;
                for(int j=0;j<a;j++) r[L++]=w[j];
                for(int k=0;k<i;k++) for(int j=a;j<b;j++) r[L++]=w[j];
                for(int j=b;j<c;j++) r[L++]=w[j];
                for(int k=0;k<i;k++) for(int j=c;j<e;j++) r[L++]=w[j];
                for(int j=e;j<n;j++) r[L++]=w[j];
                if(L<2) continue;
                int P=primlen(r,L); if(P==L) continue;
                good++; any=1;
                if(shown<8){shown++;printf("   lin-ex n=%d Y=%lld cuts(%d,%d,%d,%d) i=%d len=%d P=%d q=%d\n",n,Y,a,b,c,e,i,L,P,L/P);}
            }
        }
        if(any) wgood++;
    }
    printf("(B) n=%d p=%d  T-words with a linear-regime power pump: %lld / %lld   (total hits %lld)\n",
           n,p,wgood,nY,good);
    return 0;
}

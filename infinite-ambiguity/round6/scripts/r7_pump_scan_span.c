/* r7_pump scan2: pumping decompositions of T-words with bounded span |beta gamma delta| <= S.
   Classify the hits: case (I) both blocks in first half, (II) straddling, (III) second half;
   record q, P, whether P|h, and positions t1=|alpha beta|, t2=|alpha beta gamma delta|.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int primlen(const unsigned char*s,int L){ /* smallest period dividing L -> returns P with s=v^(L/P), v primitive */
    for(int P=1;P<=L;P++){ if(L%P) continue; int ok=1;
        for(int j=P;j<L;j++) if(s[j]!=s[j-P]){ok=0;break;}
        if(ok) return P; }
    return L;
}

int main(int argc,char**argv){
    int n=atoi(argv[1]); int S=atoi(argv[2]); int imax=argc>3?atoi(argv[3]):3;
    int h=n/2; unsigned char w[300], r[2000];
    long long nY=1LL<<(h-1);
    long long hits=0;
    long long caseI=0,caseII=0,caseIII=0, del0=0;
    long long qc[200]; memset(qc,0,sizeof(qc));
    int shown=0;
    for(long long Y=0;Y<nY;Y++){
        w[0]=1;w[h]=0; for(int j=1;j<h;j++){w[j]=(Y>>(j-1))&1;w[h+j]=w[j];}
        for(int a=0;a<=n;a++)for(int b=a;b<=n && b-a<=S;b++)for(int c=b;c<=n && c-a<=S;c++)
        for(int e=c;e<=n && e-a<=S;e++){
            int lb=b-a, ld=e-c; if(lb+ld==0) continue;
            for(int i=0;i<=imax;i++){ if(i==1) continue;
                int p=0;
                for(int j=0;j<a;j++) r[p++]=w[j];
                for(int k=0;k<i;k++) for(int j=a;j<b;j++) r[p++]=w[j];
                for(int j=b;j<c;j++) r[p++]=w[j];
                for(int k=0;k<i;k++) for(int j=c;j<e;j++) r[p++]=w[j];
                for(int j=e;j<n;j++) r[p++]=w[j];
                if(p<2) continue;
                int P=primlen(r,p); if(P==p) continue; /* primitive */
                int q=p/P;
                hits++; if(q<200) qc[q]++;
                int t1=b,t2=e;
                int deleted0 = (i==0)&&((a<=0&&0<b)||(c<=0&&0<e));
                int deletedh = (i==0)&&((a<=h&&h<b)||(c<=h&&h<e));
                if(deleted0||deletedh) del0++;
                else if(t2<=h) caseI++;
                else if(t1<=h) caseII++;
                else caseIII++;
                if(shown<12 && !(deleted0||deletedh)){
                    shown++;
                    printf("   ex n=%d Y=%ld cuts(%d,%d,%d,%d) i=%d len=%d P=%d q=%d t1=%d t2=%d P|h:%d case=%s\n",
                      n,Y,a,b,c,e,i,p,P,q,t1,t2,(h%P==0),
                      t2<=h?"I":(t1<=h?"II":"III"));
                }
            }
        }
    }
    printf("n=%d S=%d hits=%lld  [delete-defect:%lld  I:%lld II:%lld III:%lld]  q:",n,S,hits,del0,caseI,caseII,caseIII);
    for(int q=2;q<200;q++) if(qc[q]) printf(" %d:%lld",q,qc[q]);
    printf("\n");
    return 0;
}

import sys
sys.path.insert(0,'/Users/shoru/Desktop/Exp/Primitive-words-problem-/infinite-ambiguity/round6/scripts')
from r8_bar4_safe import scan, tuples
for n in (10,12):
    T,diag,pair,triple = scan(n,[0,2,3,4])
    def cov(S):
        hit=set()
        for (a,b,c,d) in S:
            hit |= set(range(a,b))|set(range(c,d))
        return sorted(set(range(n))-hit)
    print('n=%d  |triple-safe|=%d  positions NOT in any safe beta-delta: %s'%(n,len(triple),cov(triple)))
    # Bader-Moura style: for each interval I, is there a safe sigma with beta,delta inside I?
    bad=[]
    for L in range(2,n+1):
        okall=True
        for s in range(0,n-L+1):
            I=range(s,s+L)
            if not any(a>=s and b<=s+L and c>=s and d<=s+L and (b>a or d>c) for (a,b,c,d) in triple):
                okall=False; bad.append((s,L))
        if okall:
            print('   every window of length %d contains a safe sigma entirely'%L); break
    print('   windows with NO safe sigma inside (first 8):',bad[:8])

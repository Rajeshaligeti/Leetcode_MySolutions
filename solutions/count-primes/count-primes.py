class Solution:
    def countPrimes(self, n: int) -> int:
        if n<2:
            return 0
        s=[True]*n
        s[0]=s[1]=False
        i=2
        while i*i<n:
            for j in range(i*i,n,i):
                s[j]=False
            i+=1
        return sum(s)

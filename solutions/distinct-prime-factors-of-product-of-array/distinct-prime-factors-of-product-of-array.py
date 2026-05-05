class Solution:
    def distinctPrimeFactors(self, nums: List[int]) -> int:
        s=set()
        for n in nums:
            i=2
            while i*i<=n:
                if n%i==0:
                    s.add(i)
                    n//=i
                else:
                    i+=1
            if n>1:
                s.add(n)
        return len(s)


                
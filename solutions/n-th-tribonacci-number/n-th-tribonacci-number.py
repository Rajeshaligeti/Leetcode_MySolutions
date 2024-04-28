class Solution:
    def tribonacci(self, n: int) -> int:
        return reduce(lambda s,_: (s[1], s[2], sum(s)), range(n-2), (0,1,1))[2]*(n>0)
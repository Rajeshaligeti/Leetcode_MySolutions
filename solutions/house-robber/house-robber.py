class Solution:
    def rob(self, nums: List[int]) -> int:
        r1=r2=0
        for i in nums:
            r1,r2=r2,max(r2,r1+i)
        return max(r1,r2)
class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        gmax=nums[0]
        gmin=nums[0]
        cmin=cmax=0
        tot=sum(nums)
        for i in nums:
            cmax=max(i,cmax+i)
            gmax=max(cmax,gmax)
            cmin=min(i,cmin+i)
            gmin=min(gmin,cmin)
        return max(gmax,tot-gmin) if gmax>0 else gmax

class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        n=len(nums)
        nums.sort()
        l1=0
        ans=0
        for i in range(n):
            while nums[i]>nums[l1]*k:
                l1+=1
            ans=max(ans,i-l1+1)
        return n-ans
        
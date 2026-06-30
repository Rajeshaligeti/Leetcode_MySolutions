class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        cur=mx=sum(nums[:k])
        for i in range(k,len(nums)):
            cur+=nums[i]-nums[i-k]
            if cur>mx:
                mx=cur
        return mx/k
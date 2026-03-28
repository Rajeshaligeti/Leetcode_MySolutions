class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        ht={}
        n=len(nums)
        for i in range(n):
            rem=target-nums[i]
            if rem in ht:
                return [ht[rem],i]
            ht[nums[i]]=i
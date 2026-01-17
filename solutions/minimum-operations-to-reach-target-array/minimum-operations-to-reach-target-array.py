class Solution:
    def minOperations(self, nums: List[int], target: List[int]) -> int:
        n=len(nums)
        vi=(nums,target)
        seen=set()
        for i in range(n):
            if nums[i]!=target[i]:
                seen.add(nums[i])
        return len(seen)
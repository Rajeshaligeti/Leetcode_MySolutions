class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        res=[]
        l=0
        for r in range(1,len(nums)+1):
            if r==len(nums) or nums[r]!=nums[r-1]+1:
                res.append(f"{nums[l]}->{nums[r-1]}" if l!=r-1 else f"{nums[l]}")
                l=r
        return res
            
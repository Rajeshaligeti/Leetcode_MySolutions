class Solution:
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        cnt=k-1
        if cnt==0:
            return True
        for j in range(k+1,len(nums)):
            if nums[j]>nums[j-1] and nums[j-k]>nums[j-k-1]:
                cnt-=1
            else:
                cnt=k-1
            if cnt==0:
                return True
        return False

            
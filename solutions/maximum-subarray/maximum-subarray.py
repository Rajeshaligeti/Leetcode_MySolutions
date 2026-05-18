class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cur=maxa=nums[0]
        for i in nums[1:]:
            cur=max(cur+i,i)
            maxa=max(maxa,cur)
        return maxa
        

        
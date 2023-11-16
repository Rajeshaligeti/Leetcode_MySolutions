class Solution(object):
    def findDifferentBinaryString(self, nums):
        """
        :type nums: List[str]
        :rtype: str
        """
        return ''.join(['1' if num[i]=='0' else '0' for i,num in enumerate(nums)])
        
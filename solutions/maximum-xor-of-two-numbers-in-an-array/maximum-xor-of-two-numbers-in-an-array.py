class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        ans=0
        for i in range(30,-1,-1):
            ans<<=1
            pre={j>>i for j in nums}
            ans+=any(ans^1^p in pre for p in pre)
        return ans
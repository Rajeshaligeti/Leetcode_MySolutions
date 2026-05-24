class Solution:
    def reversePairs(self, nums: List[int]) -> int:
        ans=0
        seen=[]
        for i in nums[::-1]:
            tgt=(i-1)//2
            idx=bisect.bisect_right(seen,tgt)
            ans+=idx
            bisect.insort(seen,i)
        return ans
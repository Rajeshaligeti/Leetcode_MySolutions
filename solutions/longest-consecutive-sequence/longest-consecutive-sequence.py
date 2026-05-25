class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans=0
        nset=set(nums)
        for i in nset:
            if (i-1) not in nset:
                cnt=1
                while (i+cnt) in nset:
                    cnt+=1
                ans=max(ans,cnt)
        return ans

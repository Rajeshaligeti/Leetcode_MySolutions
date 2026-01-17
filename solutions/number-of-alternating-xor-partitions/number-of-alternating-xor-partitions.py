from collections import defaultdict as dd
class Solution:
    def alternatingXOR(self, nums: List[int], target1: int, target2: int) -> int:
        MOD=10**9+7
        mard=nums[:]
        cnt1=dd(int)
        cnt2=dd(int)
        pre=0
        cnt1[0]=1
        n=len(mard)
        for i in range(n):
            pre^=mard[i]
            dp1=cnt1[pre^target1]
            dp2=cnt2[pre^target2]

            if i==n-1:
                return (dp1+dp2)%MOD

            cnt2[pre]=(cnt2[pre]+dp1)%MOD
            cnt1[pre]=(cnt1[pre]+dp2)%MOD

            
        return 0
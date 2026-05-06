class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        hm={0:1}
        pre=cnt=0
        for i in nums:
            pre+=i%2
            cnt+=hm.get(pre-k,0)
            hm[pre]=hm.get(pre,0)+1
        return cnt
           
class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        hm={0:1}
        presum=cnt=0
        for i in nums:
            presum+=i
            rem=presum%k
            if rem in hm:
                cnt+=hm[rem]
            hm[rem]=hm.get(rem,0)+1
        return cnt
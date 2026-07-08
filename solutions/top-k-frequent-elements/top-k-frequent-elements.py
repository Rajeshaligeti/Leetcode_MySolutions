class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq as hq
        hs={}
        for i in nums:
            hs[i]=hs.get(i,0)+1
        return hq.nlargest(k,hs.keys(),key=hs.get)


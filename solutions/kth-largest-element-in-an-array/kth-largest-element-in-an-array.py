class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq as hq
        return hq.nlargest(k,nums)[-1]
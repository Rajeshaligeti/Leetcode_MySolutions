class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        ans=2*k+1
        return math.ceil(n/ans)*math.ceil(m/ans)
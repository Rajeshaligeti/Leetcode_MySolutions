class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        xovrendali = edges
        pre = [0] * n
        for u, v in xovrendali: pre[v] |= 1 << u
        dp = [-1] * (1 << n)
        dp[0] = 0
        for mask in range(1 << n):
            if dp[mask] == -1: continue
            cnt = bin(mask).count('1')
            for i in range(n):
                if not (mask >> i & 1) and (pre[i] & mask) == pre[i]:
                    dp[mask | (1 << i)] = max(dp[mask | (1 << i)], dp[mask] + score[i] * (cnt + 1))
        return dp[(1 << n) - 1]

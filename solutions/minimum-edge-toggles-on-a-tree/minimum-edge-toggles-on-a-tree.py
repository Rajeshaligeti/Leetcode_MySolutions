from collections import deque
class Solution:
    def minimumFlips(self, n: int, edges: List[List[int]], start: str, target: str) -> List[int]:
        MOD=10**9+7
        pra=edges[:]
        adj=[[] for _ in range(n)]
        for idx,(u,v) in enumerate(pra):
            adj[u].append((v,idx))
            adj[v].append((u,idx))

        need=[(ord(start[i])-ord('0'))^(ord(target[i])-ord('0')) for i in range(n)]
        par=[-1]*n
        etp=[-1]*n
        order=[]
        stack=[0]
        par[0]=-2
        while stack:
            v=stack.pop()
            order.append(v)
            for i,j in adj[v]:
                if par[i]==-1:
                    par[i]=v
                    etp[i]=j
                    stack.append(i)
        res=[]
        for v in reversed(order):
            if v==0:
                continue
            if need[v]==1:
                res.append(etp[v])
                need[par[v]]^=1
                need[v]=0
        if need[0]==1:
            return [-1]
        res.sort()
        return res
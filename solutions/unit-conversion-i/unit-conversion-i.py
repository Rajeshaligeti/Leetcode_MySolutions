class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        MOD=10**9+7
        n=len(conversions)+1
        grp=[[] for _ in range(n)]
        for i,j, fct in conversions:
            grp[i].append((j,fct))
        res=[0]*n
        res[0]=1
        stack=[0]
        while stack:
            i=stack.pop()
            for j, fct in grp[i]:
                res[j]=res[i]*fct%MOD
                stack.append(j)
        return res
            
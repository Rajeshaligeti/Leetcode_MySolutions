class Solution:
    def firstUniqChar(self, s: str) -> int:
        hm={}
        for i in s:
            hm[i]=hm.get(i,0)+1
        for j,c in enumerate(s):
            if hm[c]==1:
                return j
        return -1

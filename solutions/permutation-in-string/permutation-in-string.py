class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1=sorted(s1)
        n=len(s1)
        return any((s1==sorted(s2[i:i+n]) for i in range(len(s2)-n+1)))
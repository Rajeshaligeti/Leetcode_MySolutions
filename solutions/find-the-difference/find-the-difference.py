class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        a=sum(ord(c) for c in t)
        b=sum(ord(c) for c in s)
        return chr(a-b)
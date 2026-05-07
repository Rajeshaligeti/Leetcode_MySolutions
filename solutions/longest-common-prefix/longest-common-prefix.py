class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        small=min(strs)
        large=max(strs)
        i=0
        while i<len(small) and small[i]==large[i]:
            i+=1
        return small[:i]
            
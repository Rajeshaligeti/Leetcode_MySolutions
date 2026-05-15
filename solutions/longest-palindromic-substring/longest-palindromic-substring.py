class Solution:
    def longestPalindrome(self, s: str) -> str:
        res=""
        for i in range(len(s)):
            for j in (i,i+1):
                l,r=i,j
                while l>=0 and r<len(s) and s[l]==s[r]:
                    l-=1
                    r+=1
                cur=s[l+1:r]
                if len(cur)>len(res):
                    res=cur
        return res                
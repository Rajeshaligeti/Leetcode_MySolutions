class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hs={}
        l=0
        res=0
        maxf=0
        for r in range(len(s)):
            hs[s[r]]=hs.get(s[r],0)+1
            maxf=max(maxf,hs[s[r]])
            while (r-l+1)-maxf>k:
                hs[s[l]]-=1
                l+=1
            res=max(res,r-l+1)
        return res

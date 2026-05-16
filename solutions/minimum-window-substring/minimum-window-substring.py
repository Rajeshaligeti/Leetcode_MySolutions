class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need=Counter(t)
        mis=len(t)
        st=end=l=0
        for r , ch in enumerate(s):
            if need[ch]>0:
                mis-=1
            need[ch]-=1
            if mis==0:
                while l<r and need[s[l]]<0:
                    need[s[l]]+=1
                    l+=1
                if end==0 or r-l+1<end-st:
                    st,end=l,r+1
                need[s[l]]+=1
                mis+=1
                l+=1
        return s[st:end]
                
        
        
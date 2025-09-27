from collections import Counter
class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        f=Counter(s)
        g={}
        for i,j in f.items():
            if j not in g:
                g[j]=[]
            g[j].append(i)
        msize=-1
        ans=-1
        for k in g:
            size=len(g[k])
            if size>msize or(size==msize and k>ans):
                msize=size
                ans=k
        return "".join(g[ans])
            
        
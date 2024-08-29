class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        a=set(words[0])
        res=[]
        for i in a:
            cnt=min([j.count(i) for j in words])
            res+=cnt*[i]
        return res
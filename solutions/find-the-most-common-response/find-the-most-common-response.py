class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        feq={}
        for i in responses:
            unq=set(i)
            for j  in unq:
                    feq[j]=feq.get(j,0)+1
        maxcnt=max(feq.values())
        res=min(word for word in feq if feq[word]==maxcnt)
        return res
        
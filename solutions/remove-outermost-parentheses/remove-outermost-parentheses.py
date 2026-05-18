class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ans=[]
        cnt=0
        for i in s:
            if i=="(" and cnt>0:
                ans.append(i)
            elif i==")" and cnt>1:
                ans.append(i)
            cnt+=1 if i=="(" else -1
        return "".join(ans)
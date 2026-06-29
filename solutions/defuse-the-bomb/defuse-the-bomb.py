class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n=len(code)
        op=code*2
        if k==0:
            return [0]*n
        res=[]
        for i in range(n):
            if k>0:
                st=i+1
                end=i+1+k
            else:
                st=i+n-abs(k)
                end=i+n
            val=sum(op[st:end])
            res.append(val)
        return res
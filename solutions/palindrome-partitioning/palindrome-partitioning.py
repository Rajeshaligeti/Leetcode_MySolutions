class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def pali(sub):
            return sub==sub[::-1]
        def backtrack(init,path):
            if init==len(s):
                res.append(path[:])
            for end in range(init+1,len(s)+1):
                if pali(s[init:end]):
                    backtrack(end, path+[s[init:end]])
        res=[]
        backtrack(0,[])
        return res

        
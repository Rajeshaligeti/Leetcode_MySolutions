class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ans=[]
        ans.append([1])
        for i in range(numRows-1):
            curr=[1]
            for j in range(i):
                curr.append(ans[i][j]+ans[i][j+1])
            curr.append(1)
            ans.append(curr)
        return ans
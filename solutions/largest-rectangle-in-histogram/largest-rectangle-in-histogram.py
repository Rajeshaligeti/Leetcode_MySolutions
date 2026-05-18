class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxa=0
        stk=[]
        for i,h in enumerate(heights):
            st=i
            while st and h<stk[-1][1]:
                idx,hei=stk.pop()
                maxa=max(maxa,hei*(i-idx))
                st=idx
            stk.append((st,h))
        for i,h in stk:
            maxa=max(maxa,h*(len(heights)-i))
        return maxa
    

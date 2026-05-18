class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        st=[]
        hm={}
        for i in nums2:
            while st and i>st[-1]:
                val=st.pop()
                hm[val]=i
            st.append(i)
        return [hm.get(i,-1) for i in nums1]
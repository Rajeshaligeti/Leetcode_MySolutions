# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        st,pre,mad=[],None,float('inf')
        while st or root:
            while root:
                st.append(root)
                root=root.left
            root=st.pop()
            if pre is not None:
                mad=min(mad,root.val-pre)
            pre=root.val
            root=root.right
        return mad
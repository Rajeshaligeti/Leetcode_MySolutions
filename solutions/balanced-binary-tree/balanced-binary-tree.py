# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        ans=[True]
        def dfs(node):
            if not node:
                return 0
            l,r=dfs(node.left),dfs(node.right)
            if abs(r-l)>1:
                ans[0]=False
                return 0
            return 1+max(r,l)
        dfs(root)
        return ans[0]
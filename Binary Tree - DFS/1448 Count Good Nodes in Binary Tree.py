class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs (root, m):
            if not root:
                return 0
            good=root.val >= m
            m=max(m, root.val)
            return good + dfs(root.left,m) + dfs(root.right,m)
        return dfs(root,root.val)

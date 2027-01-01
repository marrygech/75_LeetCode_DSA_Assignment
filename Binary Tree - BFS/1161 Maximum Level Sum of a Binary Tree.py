class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        q, res = [root], []
        while q:
            res.append(sum(n.val for n in q))
            q = [c for n in q for c in (n.left, n.right) if c]
        return res.index(max(res)) + 1

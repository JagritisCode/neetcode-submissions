# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def isSameNode(p, q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            
            return isSameNode(p.left, q.left) and isSameNode(p.right, q.right) and p.val == q.val
        
        return isSameNode(p, q)


        

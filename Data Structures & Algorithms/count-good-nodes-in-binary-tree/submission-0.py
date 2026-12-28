# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        prev_root = float('-inf')
        self.count = 0

        def countGoodNodes(root, prev_root):
            if not root:
                return None
            
            if root.val >= prev_root:
                self.count += 1

            prev_root = max(prev_root, root.val)

            if root.left:
                countGoodNodes(root.left, prev_root)

            if root.right:
                countGoodNodes(root.right, prev_root)
            
            return self.count
        
        return countGoodNodes(root, prev_root)

        
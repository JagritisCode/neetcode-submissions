# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        self.flag = True

        def max_depth(root):
            if not root:
                return 0
            
            left_depth = max_depth(root.left)
            right_depth = max_depth(root.right)
            
            self.flag =  abs(left_depth - right_depth) <= 1 and self.flag 

            return 1 + max(left_depth, right_depth)
            
        max_depth(root)
        
        return  self.flag

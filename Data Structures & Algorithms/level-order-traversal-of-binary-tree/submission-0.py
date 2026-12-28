# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        queue = deque()
        output = []

        if root:
            queue.append(root)
                
        while queue:
            length = len(queue)
            temp_list = []

            while(length > 0):
                node = queue.popleft()
                temp_list.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)
                
                length -= 1
            
            output.append(temp_list)

        return output

        
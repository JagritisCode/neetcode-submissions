# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        output = []
        queue = deque()

        if root:
            queue.append(root)
            breadth = 0

        while(queue):
            node = queue.popleft()
            output.append(node.val)

            if node.right:
                queue.append(node.right)
            
            if node.left:
                queue.append(node.left)

            while(breadth > 0):
                queue_node = queue.popleft()

                if queue_node.right:
                    queue.append(queue_node.right)
                if queue_node.left:
                    queue.append(queue_node.left)
                
                breadth -= 1
            
            breadth = len(queue) - 1
        
        return output

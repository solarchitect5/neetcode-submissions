# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        output = []
        queue = deque()

        if root:
            queue.append(root)

        while len(queue) > 0:
            inner_list = []
            current_queue_length = len(queue)
            for _ in range(current_queue_length):
                current_node = queue.popleft()
                inner_list.append(current_node.val)
                if current_node.left:
                    queue.append(current_node.left)
                if current_node.right:
                    queue.append(current_node.right)
            output.append(inner_list)

        return output    
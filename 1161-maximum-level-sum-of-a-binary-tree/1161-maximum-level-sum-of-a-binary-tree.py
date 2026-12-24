# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from queue import Queue
from typing import Optional

class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
            
        q = Queue()
        q.put(root)
        
        level = 1
        max_val = float('-inf')
        max_level = 1

        while not q.empty():
            total = 0
            n = q.qsize()
            
            for _ in range(n):
                node = q.get()
                total += node.val

                if node.left is not None:
                    q.put(node.left)
                
                if node.right is not None:
                    q.put(node.right)

            if total > max_val:
                max_val = total
                max_level = level

            level += 1

        return max_level


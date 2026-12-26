# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        # The function maxdepth(root) returns the maximum depth of the tree with root branch root

        if root is None:
            return 0

        if root.left is None and root.right is None:
            return 1

        # case of node 3 in the example
        if root.left is not None and root.right is None:
            return self.maxDepth(root.left) + 1

        # 
        if root.left is None and root.right is not None:
            return self.maxDepth(root.right) + 1

        # case in which the two nodes are there
        if root.left is not None and root.right is not None:
             return max(self.maxDepth(root.left)+1, self.maxDepth(root.right)+1)
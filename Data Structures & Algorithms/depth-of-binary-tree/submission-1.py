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

        # case in which the two nodes are there
        return max(self.maxDepth(root.left)+1, self.maxDepth(root.right)+1)
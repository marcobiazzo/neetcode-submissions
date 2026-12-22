# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        # Starting from the root - we can just swap 2 references at any node and go deeper until we find None
        # the idea is that at any we call the same invert tree function itself recursively so we don't need to think about the 
        # whole tree loop but only about one step of the recursion

        # we can call left and right references as attributes of the node 

        if root is None:
            return None
        
        # base case
        root.left, root.right = root.right, root.left

        self.invertTree(root.left)
        self.invertTree(root.right)
        
        return root
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math

class Solution:

    def isValidBST_interval(self, root: Optional[TreeNode], interval:list):

        if root is None:
            return True

        if root.val > interval[0] and root.val < interval[1]:
            new_interval_l = [interval[0], root.val]
            new_interval_r = [root.val, interval[1]]
            return self.isValidBST_interval(root.left, new_interval_l) and self.isValidBST_interval(root.right, new_interval_r)
        else:
            return False


    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        # Promise - the function returns True or False depending on the tree branching from root being a valid Binary search tree or not

        # BST we have the children to the left that are all stricly less then root, the ones to the right are all strictly greater than root

        # Time complexity: we necessarily need to go through all the nodes we aim for O(n) - n number nodes
        # Space complexity: the largest piece of memory is the stack that is O(h) - h height of the tree

        init_interval = [-math.inf, math.inf]

        return self.isValidBST_interval(root, init_interval)
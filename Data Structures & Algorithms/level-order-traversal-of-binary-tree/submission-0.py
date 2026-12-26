# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        # This function returns a list that has at the i-th element another list that contains all the nodes in the i-th element

        # Time complexity - O(n) lower bound
        # Space complexity - O(n) lower bound (O(n+h) if we need to call a recursive function that will have a stack high h)

        def levelOrder_aug(root, cur_level, l): # root is the root node, cur_level is the level of the root node, l big list with all the nodes

            if root is None:
                return []

            if len(l) < cur_level + 1:
                l.append([root.val])
            else:
                # add the node at level cur_level to the cur_level member of the list l    
                l[cur_level].append(root.val)

            levelOrder_aug(root.left, cur_level+1, l) # updates the level 1 of the list with a one
            levelOrder_aug(root.right, cur_level+1, l) # returns an empy list that does not modify anything

            return l

        return levelOrder_aug(root, 0, [])
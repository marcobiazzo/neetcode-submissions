# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def find_node(node1, node2): # node1 one is the root of the bg tree and node2 is the node to find within that

    s = []

    if node1 is None or node2 is None:
        return []

    if node1.val == node2.val:
        s.append(node1)

    s.extend(find_node(node1.left, node2))
    s.extend(find_node(node1.right, node2))
    
    return s
    
def same_Tree(node1, node2):

    if node1 is None and node2 is None:
        return True

    if node1 is not None and node2 is None:
        return False

    if node1 is None and node2 is not None:
        return False

    if node1.val is not node2.val:
        return False

    if node1.val == node2.val:
        return same_Tree(node1.right, node2.right) and same_Tree(node1.left, node2.left)

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        # We want first to see if the node Subroot is inside Root O(n) where n is the size of the bigger tree 

        # If we find subroot in Root tree we need to check if the 2 trees are equal and to do so we need to check every element and 
        # at worst that is O(m) m number of nodes in the small tree 

        # test for the same_Tree function - we expect a 
        # Case 1: True 
        # Case 2: False
        print("Same tree", same_Tree(root.left, subRoot))

        # test the find node as well - and we expect 
        # Case 1: One element list with only the reference 2
        # Case 2: One element with only the reference to 2
        print("Find node", find_node(root,subRoot))
        
        found = False
        # find the nodes in Root that match Subroot
        for l in find_node(root, subRoot):
            if same_Tree(l, subRoot):
                found = True
                return found

        return found
        
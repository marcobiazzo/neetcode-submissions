# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

       # prev_nd = address of the  
       # cur_nd = current node
        prev_nd = None # this is the address None
        cur_nd = head # this is the address of node with label 0
        if head is not None: next_nd = head.next # this is the address of node with label 1

        while cur_nd is not None: 

            cur_nd.next = prev_nd # we make the one change we need 

            # then we shift all the temps
            prev_nd = cur_nd
            cur_nd = next_nd
            next_nd = next_nd.next if next_nd is not None else None

        return prev_nd


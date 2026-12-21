# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import math

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        # tortoise and hare
        # fast = the fast node 
        # slow = the slow node
        fast = head
        slow = head

        while fast is not None and fast.next is not None: 
            
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                return True


        return False
        
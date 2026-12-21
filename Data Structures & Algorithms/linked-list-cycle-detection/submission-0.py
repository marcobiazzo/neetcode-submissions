# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import math

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        # result = our result that can be True if we find the value infinity, False if we find the value None
        # cur = the node were we are at currently

        cur = head

        while (cur is not None) and (cur.val is not math.inf):
            cur.val = math.inf
            cur = cur.next
        
        result = False if cur is None else True

        return result
        
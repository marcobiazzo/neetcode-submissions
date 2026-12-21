# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # In this exercise I want to go until th end of the list and come back by starting another loop
        # l = counter of the length of the llist
        # nd = current node where we are at
        # counter = counter of the second pass on the list

        # Input: head = [1,2], n = 2

        l = 1
        nd = head

        # measuring the length of the linked list
        while nd.next is not None:
            nd = nd.next
            l += 1

        counter = 0
        nd = head
        prev_nd = None

        while counter != l - n :
            
            prev_nd = nd
            nd = nd.next
            counter += 1
        
        if n == l:
            return head.next

        # remove the nth node
        prev_nd.next = nd.next

        return head

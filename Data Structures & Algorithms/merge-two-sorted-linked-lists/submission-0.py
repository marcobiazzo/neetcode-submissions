# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        # we are using the dummy idea - we basically create aother linked list with one facke node and we add to that node 
        # On each step you hook the minimum of the red and blue
        # After you hook it - you reconsider the 2 tops of the list with the same criteria again

        # I want to use the same notation as before and use r for the first red node
        # r = first red node 
        # b = first blue node
        # dummy = the first node of the new list 


        dummy = ListNode()
        r = list1
        b = list2
        tail = dummy
        while r is not None and b is not None: 
            
            if r.val <= b.val:
                tail.next = r
                tail = r
                r = r.next
            else:
                tail.next = b
                tail = b
                b = b.next
        if r is None:
            tail.next = b
        else:
            tail.next = r

        return dummy.next
        
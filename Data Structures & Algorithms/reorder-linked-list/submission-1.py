# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def find_penultimate(self, right):

                while right.next.next is not None: # we stop when we are on the penultimate node
                    right = right.next

                return right    

    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # left = reference to the node before the one that's being changed
        # right = reference to the node that is being shifted and put in front of left (this node will be in the len(list)-2 position)

        # once fast is inbetween slow and slow+1 then we move slow to slow +1 and fast to the last elemnt again

        if head.next is None or head.next.next is None:
            return None

        left = head
        right = self.find_penultimate(head)

        while right.next is not left and left is not right: 

            temp = left.next
            left.next = right.next
            right.next.next = temp
            right.next = None
            left = left.next.next

            # find the new penultimate 
            right = self.find_penultimate(head)

        return None

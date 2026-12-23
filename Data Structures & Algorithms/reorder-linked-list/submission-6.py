# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def find_middle(head): # find the middle and split the 2 lists 

        # Finding the middle point
        # slow = slow reference 
        # fast = that is going to be our fast reference

        slow = head
        fast = head.next

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        final_head = slow.next
        slow.next = None

        return final_head # this function returns a pointer to the first element of the second piece of list

def reverse_list(head):

        rev_head = head

        # as first thing we reach the end of the list to reverse 
        while rev_head.next is not None:
            rev_head = rev_head.next

        # now rev_head is our pointer to the last element
        # and then we start reversing 

        temp_head = head # this is the temporary head of the linked list whiel we are reversing it 
        end = rev_head.next

        while head is not rev_head:
            head = head.next
            temp_head.next = end 
            rev_head.next = temp_head
            end = temp_head
            temp_head = head

        return rev_head

def merge(h1, h2):

    # we just need to put a value from h2 in front of the value from h1 until the end 

    pointer1 = h1
    pointer2 = h2

    while h2 is not None:

        h2 = h2.next
        pointer2.next = pointer1.next
        pointer1.next = pointer2

        pointer1 = pointer1.next.next
        pointer2 = h2

    return h1

def print_ll(head):

    l = []
    while head is not None:
        l.append(head.val)
        head = head.next
    print(l)


class Solution:

    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # We are using the fast and slow pointer trick + reverse linked + merge 2 
        # slow pointer trick to find the middle 
        # we use the reverse linked to reverse the second half
        # we use the merge 2 linked lists - to find the new final list 
        
        # After this while the list to reverse is slow.next
        if head is None or head.next is None or head.next.next is None:
            return None

        # we find the middle head through the function defined above - also the 2 lists are split
        mh = find_middle(head)
        print_ll(head)
        print_ll(mh)

        # reverse the list starting from the node right after the middle i.e. mh
        rev_head = reverse_list(mh) 
        print_ll(rev_head)


        merge(head, rev_head)
        

        return None

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        slow_tail = slow
        # find the mid slow is now the mid point
        while fast and fast.next:
            slow_tail = slow_tail.next # shift slow by one
            fast = fast.next.next
        
        # reverse l2
        prev = None
        curr = slow_tail.next
        slow_tail.next = None # cut the slow list

        while curr:
            curr_next = curr.next
            curr.next = prev
            prev = curr
            curr = curr_next
        
        # merge reordering alternating nodes
        l2 = prev
        l1 = slow
        while l2:
            l1_next, l2_next = l1.next, l2.next
            l1.next = l2
            l2.next = l1_next
            l1, l2 = l1_next, l2_next
        
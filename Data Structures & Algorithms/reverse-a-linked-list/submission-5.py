# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        while curr:
            # store next node in a var
            nextNode = curr.next 
            # change the next pointer to reverrsed direction
            curr.next = prev
            # # advance prev to the node we just reversed, and move curr to the saved next node this moves the iteration forward
            prev = curr
            curr = nextNode
        return prev
            
             

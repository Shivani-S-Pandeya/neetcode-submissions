# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. find the middle point of linked list
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # the node next to slow pointer will be the second half
        second = slow.next

        # 2. reverse the second half
        slow.next = None #this sets the first half in 1 list e.g. 1 -> 2 -> 3 -> None
        prev = None #initiatlizing a pointer prev to None which we will use for reversal

        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        
        # 3. Merge the two lists
        first, second = head, prev # by the end of reversal; the head of second list is prev
        while second: #second is the deciding factor as it could be smaller than first
            tmp1, tmp2 = first.next, second.next #saving the pointers before any move
            first.next = second
            second.next = tmp1
            first = tmp1 #move first to next node
            second = tmp2 #move second to next node
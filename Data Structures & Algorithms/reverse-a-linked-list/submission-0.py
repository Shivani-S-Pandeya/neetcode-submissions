# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr: #while curr is not null
            nxt = curr.next #saving the forward pointer to move forward
            curr.next = prev #reversing the link
            prev = curr #the prev node becomes the current node
            curr = nxt #the curr becomes the next node
        return prev #at the end, curr is null and prev becomes head node
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # using fast and slow: Tortoise and Hare (space: O(1), time: O(n))
        slow, fast = head, head

        while fast and fast.next: #fast and fast.next is not null.
            slow = slow.next # moves forward once
            fast = fast.next.next #moves forward twice

            if slow == fast:
                return True
        return False #if null; then there's no cycle

"""
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # using hashset (space: O(n), time: O(n))
        curr = head
        seen = set()

        while curr:
            if curr in seen: #seen the node before
                return True
            seen.add(curr)
            curr = curr.next
        return False #curr reached Null (out of while) so cycle doesnt exist
"""
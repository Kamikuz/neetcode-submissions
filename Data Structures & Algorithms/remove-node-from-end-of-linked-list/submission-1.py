# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None

        c = 0
        cur = head

        # counts
        while cur:
            c += 1
            cur = cur.next

        if c == 1:
            return None

        #removal
        prev, cur = None, head
        for _ in range(c - n):
            prev, cur = cur, cur.next
        
        # target
        if prev:
            prev.next = cur.next if cur else None
        else:
            return head.next

        return head
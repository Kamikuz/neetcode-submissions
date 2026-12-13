# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # using slow and fast pointer to find mid node
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        #extract rest half node in reversed order
        cur = slow.next
        prev = slow.next = None

        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        # merge the
        front, back = head, prev
        while back:            
            t1, t2 = front.next, back.next
            front.next = back
            back.next = t1
            front, back = t1, t2

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        cur, cur1, cur2 = res, list1, list2
        while cur1 or cur2:
            if cur2 and cur1:
                if cur2.val < cur1.val:
                    cur.next = ListNode(val=cur2.val)
                    cur2 = cur2.next
                else:
                    cur.next = ListNode(val=cur1.val)
                    cur1 = cur1.next
            else:
                if cur1:
                    cur.next = cur1
                else:
                    cur.next = cur2
                break
            cur = cur.next
        return res.next
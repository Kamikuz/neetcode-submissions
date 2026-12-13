"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        res = defaultdict(lambda: Node(0))
        res[None] = None

        cur = head
        while cur:
            res[cur].val = cur.val
            res[cur].next = res[cur.next]
            res[cur].random = res[cur.random]
            cur = cur.next
        
        return res[head]
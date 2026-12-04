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
        hashset = {None : None}

        cur = head
        while cur:
            copy = Node(cur.val)
            hashset[cur] = copy
            cur = cur.next

        cur = head
        while cur:
            node = hashset[cur] 
            node.next = hashset[cur.next]
            node.random = hashset[cur.random]
            cur = cur.next
        return hashset[head]
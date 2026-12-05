# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        res = []

        for i in range(len(lists)):
            cur = lists[i]
            while cur:
                res.append(cur.val)
                cur = cur.next

        res.sort()

        dummy = ListNode()
        tail = dummy
        for n in res:
            tail.next = ListNode(n)
            tail = tail.next

        return dummy.next
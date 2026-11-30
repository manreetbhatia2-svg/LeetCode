# 206. Reverse Linked List
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        p = head
        q = None
        while(p is not None):
            r = q
            q = p
            p = p.next
            q.next = r
        head = q
        return head
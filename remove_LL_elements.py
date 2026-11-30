#203. Remove Linked List Elements
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        while (head is not None and head.val == val):
            head = head.next
        curr = head
        while (curr is not None and curr.next is not None):
            if (curr.next.val is val):  
                curr.next = curr.next.next
            else:
                curr = curr.next
        
        return head
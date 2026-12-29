# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        result = None

        if (not head):
            return head
        elif head.next==None:
            return head

        
        prev = head
        ptr = head.next

        while (ptr.next != None):
            
            temp = ptr.next
            ptr.next = prev
            prev = ptr
            ptr = temp

        ptr.next = prev
        head.next = None

        return ptr

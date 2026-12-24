# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, h1: Optional[ListNode], h2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        temp = dummy
        carry = 0
        
        while h1 or h2 or carry:
            total = (h1.val if h1 else 0)+(h2.val if h2 else 0) + carry
            carry = total//10
            x = ListNode(total %10)
            temp.next = x
            temp = temp.next
            
            if h1: h1 = h1.next
            if h2: h2 = h2.next
            
        return dummy.next
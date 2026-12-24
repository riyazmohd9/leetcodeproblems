# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:

            d  = ListNode(0, head)
            temp = d
            while temp.next and temp.next.next:
                a, b = (temp.next, temp.next.next)
                a.next = b.next
                b.next = a
                temp.next = b
                temp = a
            return d.next

        

        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        
        l3= ListNode()
        
        carry=0
        curr=l3
        while l1 is not None or l2 is not None or carry:
            a=l1.val if l1 else 0
            b=l2.val if l2 else 0
            total=a+b+carry
            digit=total%10
            carry=total//10
            curr.next=ListNode(digit)
            curr=curr.next

            if l1:
                l1=l1.next
            if l2:
                l2=l2.next

        return l3.next
        

       
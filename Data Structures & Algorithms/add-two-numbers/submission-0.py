# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self,head):
        prev = None
        curr = head
        while curr:
            nextnode = curr.next
            curr.next = prev
            prev = curr
            curr = prev
        return prev

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head1 = l1
        head2 = l2
        dummy = ListNode(-1)
        curr = dummy
        carry = 0
        while head1 or  head2 or carry:
            s =carry
            if head1:
                s+=head1.val
                head1 = head1.next
            if head2:
                s+=head2.val
                head2 = head2.next
            carry = s//10
            digit = s%10
            curr.next = ListNode(digit)
            curr = curr.next

        return dummy.next

        

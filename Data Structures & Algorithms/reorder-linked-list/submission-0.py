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
            curr = nextnode
        return prev
    def reorderList(self, head: Optional[ListNode]) -> None:
        count = 0
        curr = head
        while curr:
            count+=1
            curr = curr.next
        curr = head
        count = (count-1)//2
        while count:
            curr = curr.next
            count -=1
        reversehead = self.reverse(curr.next)
        curr.next = None
        dummynode = ListNode(-1)
        curr1 = dummynode
        curr = head
        while reversehead:
            curr1.next = curr
            curr = curr.next
            curr1 = curr1.next
            curr1.next = reversehead
            reversehead = reversehead.next
            curr1 = curr1.next
        if curr:
            curr1.next = curr


        
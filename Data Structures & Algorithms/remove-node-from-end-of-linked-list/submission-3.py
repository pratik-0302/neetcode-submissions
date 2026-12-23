class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next

        dummy = ListNode(0, head)
        curr = dummy
        
        # Move (count - n) steps from dummy to land right before the target node
        for _ in range(count - n):
            curr = curr.next

        curr.next = curr.next.next
        return dummy.next

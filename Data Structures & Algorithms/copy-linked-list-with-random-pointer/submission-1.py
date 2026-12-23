"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        copymap = {}
        curr = head
        while curr:
            copymap[curr] = Node(curr.val)
            curr = curr.next
        
        for real,copy in copymap.items():
            if real.next:
                copy.next = copymap[real.next]
            if real.random:
                copy.random = copymap[real.random]
        return copymap[head]
        
class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

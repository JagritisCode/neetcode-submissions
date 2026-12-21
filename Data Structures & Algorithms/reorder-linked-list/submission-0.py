# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next:
            return

        #mid
        slow, fast = head, head

        while(fast.next and fast.next.next):
            slow = slow.next
            fast = fast.next.next

        #reversing the other half of linked list
        ll2 = slow.next
        slow.next = None
        prev = None

        while(ll2):
            nextNode = ll2.next
            ll2.next = prev
            prev = ll2
            ll2 = nextNode
        
        #concatenating both
        first = head
        second = prev

        while second:
            nextFirst = first.next
            nextSecond = second.next
            first.next = second
            second.next = nextFirst
            first = nextFirst
            second = nextSecond
            

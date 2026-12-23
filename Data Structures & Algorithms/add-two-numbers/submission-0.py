# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry = 0 
        result = []

        while(l1 and l2):
            total = l1.val + l2.val
            result.append((total + carry) % 10)
            carry = (total + carry) // 10
            l1 = l1.next
            l2 = l2.next
        

        while(l1 or l2):
            if l1:
                result.append((l1.val + carry) % 10)
                carry = (l1.val + carry) // 10
                l1 = l1.next
            elif l2:
                result.append((l2.val + carry) % 10)
                carry = (l2.val + carry) // 10
                l2 = l2.next

        if carry != 0 :
            result.append(carry)
        
        prev = head = ListNode()

        for num in result:
            node = ListNode(num)
            prev.next = node
            prev = prev.next
        
        return head.next


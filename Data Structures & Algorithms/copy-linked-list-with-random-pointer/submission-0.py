class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = head
        new_list = prev = Node(0)
        addr_dict = {}

        while(head):
            new_node = Node(head.val)
            prev.next = new_node
            prev = prev.next
            addr_dict[head] = new_node
            head = head.next
        
        head2 = new_list

        while(dummy):
            if dummy.random is None:
                new_list.next.random = None
            else:
                new_list.next.random = addr_dict[dummy.random]
            dummy = dummy.next
            new_list = new_list.next
        
        return head2.next

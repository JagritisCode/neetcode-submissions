class DoublyLinkedList:
    def __init__(self, key=0, value=0, prev = None, next = None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = next

class LRUCache:
    def print_list(self):
        lst = []
        curr = self.head
        while curr.next is not None:
            lst.append([curr.key, curr.value ])
            curr = curr.next
        print(lst)
        return
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.list_addr = {}
        self.head = DoublyLinkedList()
        self.tail = DoublyLinkedList()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def delete_node(self, node):
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        return
    
    def insert_node(self, node):
        next_node = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = next_node
        next_node.prev = node
        return 

    def get(self, key: int) -> int:
        if key not in self.list_addr:
            return -1
        
        node = self.list_addr[key]
        self.delete_node(node)
        self.insert_node(node)
        # self.print_list()
        # print('---')
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.list_addr:
            node = self.list_addr[key]
            self.delete_node(node)
            del self.list_addr[node.key]
        
        if len(self.list_addr) == self.capacity:
            lru = self.tail.prev
            self.delete_node(lru)
            del self.list_addr[lru.key]
        
        node = DoublyLinkedList(key, value)
        self.list_addr[key] = node
        self.insert_node(node)
        # self.print_list()
        # print(self.list_addr.keys())
        # print('---')
        
        return
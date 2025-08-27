class node:
    def __init__(self,val = None):
        self.val = val
        self.next = None
        self.prev = None
class dll:
    def __init__(self):
        self.head = None
    def push(self,data):
        newnode = node(data)
        newnode.next = self.head
        if self.head is not None:
            self.head.prev = newnode
        self.head = newnode
    def lprint(self):
        


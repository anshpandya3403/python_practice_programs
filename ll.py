class node:
    def __init__(self,val = None):
        self.val = val
        self.next = None
class llist:
    def __init__(self):
        self.head = None
    #method to print list
    def printl(self):
        printval = self.head
        while printval is not None:
            print(printval.val)
            printval = printval.next
    #method to insert element at beginning
    def insertbeginning(self,bdata):
        newnode = node(bdata)
        newnode.next = self.head
        self.head = newnode
    #method to remove node
    def removenode(self,nodekey):
        headval = self.head
        if headval is not None:
            if headval.val == nodekey:
                self.head = headval.next
                headval = None
                return
        while headval.val is not None:
            if headval.val == nodekey:
                break
            prev = headval
            headval = headval.next
        if headval == None:
            return
        prev.next = headval.next 
        headval = None
    #method to insert node at end

    def insertend(self,edata):
        newnode = node(edata)
        if (self.head is None):
            self.head = newnode
            return
        headval = self.head
        while headval.next:
            headval = headval.next
        headval.next = newnode

    #method to insert node in middle
    def insertmid(self,key,data):
        newnode = node(data)
        headval = self.head
        if headval is not None:
            if headval.val == key:
                newnode.next = headval.next
                headval.next = newnode
                return
        while headval.val is not None:
            
            headval = headval.next
            if headval.val == key:
                break
            
        if headval == None:
            return
        newnode.next = headval.next
        headval.next = newnode
        

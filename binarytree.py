class node:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None
    def insert(self,data):
        if data < self.val:
            if self.left is None:
                self.left = node(data)
            else:
                self.left.insert(data)
        elif data>self.val:
            if self.right is None:
                self.right = node(data)
            else:
                self.right.insert(data)
        else:
            self.val = data
    def printtree(self):
        if self.left:
            self.left.printtree()
        print(self.val)
        if self.right:
            self.right.printtree()


root = node(3)
root.insert(4)
root.insert(1)
root.insert(2)
root.printtree()
        



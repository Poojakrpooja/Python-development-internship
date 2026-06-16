class node:
    def __init__(self,data):
        self.data=data
        self.ref=None
class linkedlist:
    def __init__(self):
        self.head=None
    def add_end(self,data):
        newnode=node(data)
        if self.head==None:
           self.head=newnode
           newnode.ref=newnode
        else:
            n=self.head
            while n.ref !=self.head:
                n=n.ref
            n.ref=newnode
            newnode.ref=self.head
    def display(self):
        if self.head == None:
            print("Circular linked list is empty")
        else:
            n=self.head
            while True:
                print(n.data,"<->",end=" ")
                n=n.ref
                if n==self.head:
                    break
            print("null")

l=linkedlist()
l.add_end(10)
l.add_end(20)
l.add_end(30)
l.display()
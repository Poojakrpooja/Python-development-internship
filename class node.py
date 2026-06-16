class node:
    def __init__(self,data):
        self.data=data
        self.ref=node
        self.prev=None
class linkedlist:
    def __init__(self):
        self.head=None
    def add_begin(self,data):
        newnode=node(data)
        newnode.next=self.head
        if self.head!=None:
            self.head.prev=newnode
        self.head=newnode    

    def display(self):
        if self.head is None:
            print("linked list is empty ")
        else:
            n=self.head
            while n!=None:
                print(n.data,"<->",end=" ")
                n=n.next
            print("Null")
    def revdisplay(self):
        n=self.head
        while (n !=None):
            n=n.next
        while (n):
            print(n.data,"<->",end=" ")
            n=n.prev
        print("Null")

l=linkedlist()
l.add_begin(10)
l.add_begin(20)
l.add_begin(30)
l.display()
l.revdisplay()


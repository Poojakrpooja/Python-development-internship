class Node:
    def __init__(self,data):
        self.data=data
        self.ref=None
class linkedlist:
    def __init__(self):
        self.head=None
        
    def add_begin(self,data):
            newmode=Node(data)
            newmode.ref=self.head
            self.head=newmode
    def display(self):
        if self.head==None:
            print("linked list is empty")
        else: 
            n=self.head
            while n!=None:
                print(n.data,"-->",end=" ")
                n=n.ref

l= linkedlist()
l.add_begin(10)
l.add_begin(20)
l.add_begin(30)
l.display()

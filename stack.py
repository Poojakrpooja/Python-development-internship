class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top=None
    def is_empty(self):
        return self.top==None
    
    def push(self,data):
        newnode=Node(data)
        newnode.next=self.top
        self.top=newnode

    def pop(self):
        if self.is_empty():
            print("stack is empty cann't pop")
        else:
            p=self.top.data
            self.top=self.top.next
            print("Popped :",p)
    def peek(self):
        if self.is_empty():
            print("stack is empty")
        else:
            print("peek :",self.top.data)
    def display(self):
        if self.is_empty():
            print("stack is empty")
        else:
            n=self.top
            while(n):
                print(n.data,end=" ")
                n=n.next
            print()
s=stack()
s.push(10)
s.push(20)
s.push(30)
s.display()
s.peek()
s.pop()
s.display()
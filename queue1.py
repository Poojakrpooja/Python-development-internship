class node:
    def __init__ (self,data):
        self.data=data
        self.next=None
front=None
rear=None
def enqueue(val):
    global front,rear
    newnode=node(val)
    if rear is None:
        front=rear=newnode
    else:
        rear.next=newnode
        rear=newnode
def dequeue():
    global front,rear
    if front ==None:
        print("queue is empty")
    v=front.data
    front=front.next
def display():
    n=front
    print("queue")
    while(n):
        print(n.data,end=" ")
        n=n.next

enqueue(10)
enqueue(20)
enqueue(30)
display()
dequeue()
display()
size=4
queue=[None]*size
front=-1
rear=-1
def enqueue(val):
    global front,rear
    if (front == 0 and rear==size-1) or((rear+1)%size==front):
        print("circular queue is full")
    else:
        if front == -1:
            front=0
        rear =(rear+1)%size
        queue[rear]=val
        print(val,"value added in queue",rear)
def  dequeue():
    global front,rear
    if front==-1:
        print("circular queue is empty")
        return
    print("deleted queue:",queue[front])
    if (front==rear):
        front=rear=-1
    else:
        front=(front+1) % size
def display():
    if front==-1:
        print("circular queue is empty")
    i=front
    while True :
        print(queue[i],end =" ")
        if i ==rear:
            break
        i=(i+1)%size
enqueue(10)
enqueue(20)
enqueue(30)
enqueue(40)
display()
dequeue()
display()
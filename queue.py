MAX=4
queue=[None]*MAX
front=-1
rear=-1
def enqueue (val):
    global front,rear
    if rear==MAX-1:
        print("queue is full")
        return
    if front == -1:
        front=0
    rear+=1
    queue[rear]=val
def dequeue():
    global front,rear
    if front ==-1 or front>rear:
        print("queue is empty")
    else:
        val= queue[front]
        front+=1
        print("deleted from front:",val) 
def display():
    if front ==-1 or front>rear:
        print("queue is empty")
    else:
        print("queue")
        for i in range(front,rear+1):
            print(queue[i],end=" ")
enqueue(10)
enqueue(20)
enqueue(30)
display()
dequeue()
display()
MAX=5
stack=[None]*MAX
top=-1
def push(value):
    global top
    if top == MAX-1:
        print("stack is full")
    else:
        top+=1
        stack[top]=value
        print("pushed:",value)
def pop():
    global top
    if top==-1:
        print("stack is empty")
    else:
        p=stack[top]
        top-=1
        print("popped:",p)
def peek():
    if top ==-1:
        print("stack is empty")
    else:
        print("Top element:",stack[top])
def is_empty():
    return top==-1
def is_full():
    return top==MAX-1
def display():
    if is_empty():
        print("stack is empty")
    else:
        print("stack elements")
        for i in range(top,-1,-1):
            print(stack[i])
push(10)
push(20)
push(30)
push(40)
push(50)
display()
peek()
pop()
display()
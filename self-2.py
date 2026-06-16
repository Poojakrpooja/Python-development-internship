
class node:
    def __init__(self,data):
        self.data=data
        self.ref=None

class Linkedlist:
    def __init__(self):
        self.head=None

    def add_end(self,data):
        newnode=node(data)
        if self.head == None:
            self.head=newnode
            newnode.ref=newnode
        else:
            n=self.head
            while n.ref!=self.head:
                n=n.ref
            n.ref=newnode
            newnode.ref=self.head

    def search(self,x):
        n=self.head
        while(n!=None):
            if(n.data==x):
                print(x,"song founded")   
                return
            n=n.ref
        print("not found")


    def display(self):
        if self.head == None:
            print(" Linked list is empty")
        else:
            n=self.head
            while True:                                 #modification
                print(n.data,"-->",end=" ")
                n=n.ref
                if n==self.head:
                    break
            print("head")


l=Linkedlist()
while(True):

    print("########  menu  ######## \n 1)create song  \n 2)playlist \n 3)select the song \n 4)exit")
    ch=int(input("enter the choice:"))
    if(ch==1):
        s=int(input("how many songs:"))
        for i in range(s):
            v=input("enter the song name:")
            l.add_end(v)
    elif(ch==2):
        print("here your playlist")
        l.display()
    elif(ch==3):
        x=input("enter the song name  for search")
        l.search(x)
    elif(ch==4):
        exit

    else:
        print("invalid input")
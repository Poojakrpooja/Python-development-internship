size=10
class node:
    def __init__ (self,key):
        self.key=key
        self.next=None
hash_t=[None]*size
def hash_function(value):
    if isinstance(value,int):
        return value%size
    elif isinstance(value,str):
        sum_of_chars=0
        for char in value:
            sum_of_chars+=ord(char)
        return sum_of_chars%size
def insert(value):
    index=hash_function(value)
    newnode=node(value)
    newnode.next=hash_t[index]
    hash_t[index]=newnode
def display():
    print("Hashtable using chain")
    for i in range(size):
        print("index",i,end=" ")
        temp=hash_t[i]
        while temp:
            print(temp.key,"->",end="")
            temp=temp.next
        print("null")
insert(10)
insert(20)
insert(30)
insert(23)
insert(33)
insert("MOM")
insert("Tom")
insert("Tim")
insert("Rob")
display()
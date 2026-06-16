SIZE =10
hash_t=[-1]*SIZE

def insert(key):
    index=key%SIZE
    org_ind =index
    while hash_t[index] != -1:
        index =(index+1)%SIZE
        if index == org_ind:
            print("hash table is full")
            return
        hash_t[index]=key

def display():
    for i in range(SIZE):
        print(i,"->",hash_t[i])

insert(5)
insert(2)
insert(7)
insert(25)
display()
n=int(input("enter the value")) # 5
k=int(input("enter the vaule"))# 2
arr=list(map(int,input().split()))# 1 2 3 4 5
max=-1
for i in range(0,len(arr)-k+1):
    temp=arr[i:i+k]   
    print(arr[i:i+k])
    x=1
    s=0
    for j in temp:
        s+=(j*x)
        x+=1
        if(s>max):
            max=s
print(max)
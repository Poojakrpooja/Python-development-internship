arr=list(map(int,input().split()))
right=1
left=1
count=0
for i in range(len(arr)):
    if arr[i]==left:
        count+=1
print(count)
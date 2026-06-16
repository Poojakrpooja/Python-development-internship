arr=[1,2,3,4,5,6,7]
target=13
n=len(arr) 
for i in range(n):
    for j in range(i+1,n):
        if arr[i]+arr[j]==target:
            print([i,j])
n=int(input())
status=list(map(int,input().split()))
l=list(map(int,input().split()))
sum=0
for i in range(n):
    if status [i]==0:
        sum=sum+1-l[i-1]
print(sum)
n=int(input("enter number of machines:"))
arr=list(map(int,input("enter the bulb:").split()))
min_val=min(arr)
print("total number of bulbes:",min_val*n)

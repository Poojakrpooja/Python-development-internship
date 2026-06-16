def insertion_sort(arr):
    swap_count=0
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]> key:
            arr[j+1]=arr[j]
            j-=1
            swap_count+=1
        arr[j+1]=key
    return swap_count
arr=[5,4,3,2,1]
count=insertion_sort(arr)
print("sorted arry",arr)
print(" number of swap",count)
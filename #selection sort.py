#selection sort
def sort(nums):
    swapcount=0
    for i in range(len(nums)):
        minpos=i
        for j in range(i,len(nums)):
            if nums[j]<nums[minpos]:
                minpos=j
            if minpos!=i:
                temp=nums[i]
                nums[i]=nums[minpos]
                nums[minpos]=temp
                swapcount+=1
    return swapcount
nums=[5,4,3,2,1]
count=sort(nums)
print("sorted list:",nums)
print("total swaps:",count)
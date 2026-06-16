#bubble sort
def sort(nums):
    swapcount=0
    for i in range(len(nums)-1,0,-1):
        for j in range(i):
            if nums[j]>nums[j+1]:
                temp=nums[j]
                nums[j]=nums[j+1]
                nums[j+1]=temp
                swapcount+=1
    return swapcount
nums=[5,4,3,2,1]
count=sort(nums)
print("sorted list:",nums)
print("total swaps:",count)
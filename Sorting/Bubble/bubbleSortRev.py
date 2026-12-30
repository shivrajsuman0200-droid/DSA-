# reverse sorting using bubble sort
# pushing the smaller elements towards the right
nums = [2,3,5,1,2,7,9,11,0,100]
n=len(nums)
for i in range(n):
    notSwap=True
    for j in range(n-1):
        if nums[j]<nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]
            notSwap=False
    if notSwap:
        break
print(nums)

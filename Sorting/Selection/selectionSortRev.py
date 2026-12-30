# Again the intutiton will be same 
# this time we will find the largest and will replace it with the first smallest
# will use for loop this time

nums = [2,3,5,1,2,7,9,11,0]
n = len(nums)
max_index = 0
for i in range(n): #2
    max_index=i
    for j in range(i+1,n): #3 5 1 2 7 9 11 0 
        if nums[max_index]<nums[j]: # 2<3 3>5! 5>1 5>2 5>7!! 7>9!! 9>11!! 11>0
            max_index=j # value of mi = 3 5 . . 7 9 11 .
    nums[max_index],nums[i]=nums[i],nums[max_index]
print(nums)



            




'''
Intitution:
Find the smallest element and swap it with the first element.
Now ignore the first element (it's sorted).
Find the smallest element in the remaining array and swap it with the next element.
Keep repeating.'''


# nums = [2,3,5,1,2,7,9,11,0]
nums = [1, 2, 3, 4, 5]
min_index=0
i=0
j=1
while i<len(nums): # i<9
    min_index=i
    while j<len(nums): # j<9 2<9 3<9 4<9.....8<9 
        if nums[min_index]>nums[j]: # 2>3 2>5 2>1!! 2>2 2>7 2>9 2>11 2>0!!! 
            min_index=j # m_i_v = 3 0 
        j+=1 #j=2 3 4 5 | j=2 j=3 j=4
    nums[i],nums[min_index]=nums[min_index],nums[i]
    i+=1
    j=i+1
print(nums)

# time complexity = O(n2)
# space complexity = O(1)

# Caution: Always reset min_index = i at the beginning of every pass. Otherwise, it may retain an index from the previous pass and compare against an element in the already sorted portion.


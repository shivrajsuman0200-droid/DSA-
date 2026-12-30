'''
1. Compare two adjacent elements.
2. If they are in the wrong order, swap them.
3. Continue comparing adjacent elements until you reach the end of the unsorted portion.
4. After the first pass, the largest element reaches the last position.
5. Repeat the process, ignoring the elements already sorted at the end.
6. Continue until the entire array is sorted.'''

nums = [2,3,5,1,2,7,9,11,100]
n=len(nums)
count=0
for j in range(n):
    no_swap=True
    for i in range(n-1-j):
        # count+=1
        if nums[i]>nums[i+1]:
            nums[i],nums[i+1]=nums[i+1],nums[i]
            no_swap=False
    if no_swap:
        break
    
print(nums)
# print(count)

# j → Counts the number of passes.
# i → Compares adjacent elements.
# n-1-j → Reduces the comparisons after every pass because the largest elements are already sorted at the end.

# count is used to see the number of times the inner loop runs without no_swap

# . The flag no_swap is reset on every pass, and the loop breaks only when a pass makes no swaps. It prints [0, 1, 2, 2, 3, 5, 7, 9, 11].

# time complexity = O(n2)
# in best case its O(n)
# spcae complexity = O(1)

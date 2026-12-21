# 1. What is Sliding Window?
# Sliding Window is a technique used to solve problems involving a continuous portion of an array or string (called a subarray or substring).

# Instead of repeatedly calculating values for every possible subarray, we maintain a window and update it as it moves.

# A. Fixed-size Sliding Window
# The window size remains constant.

# Example: Find the maximum sum of any 3 consecutive elements.
arr=[2, 1, 5, 1, 3, 2]
k=3
window_sum=sum(arr[:k])
max_sum=window_sum
for i in range(k,len(arr)):
    window_sum+=arr[i]# Add the new element
    window_sum-=arr[i-k]# Remove the old element
    max_sum=max(max_sum,window_sum)
print(max_sum)

# Smallest Subarray Sum Greater Than x
# Solved
# Difficulty: EasyAccuracy: 37.07%Submissions: 181K+Points: 2Average Time: 20m
# Given an integer x and an array of integers, arr[]. Find the length of the smallest subarray whose sum is strictly greater than x.

# If no such subarray exists, return 0.

# Examples:

# Input: x = 51, arr[] = [1, 4, 45, 6, 0, 19]
# Output: 3
# Explanation: The smallest subarray with a sum greater than 51 is [4, 45, 6], whose sum is 55 and length is 3.
# Input: x = 100, arr[] = [1, 10, 5, 2, 7]
# Output: 0
# Explanation: No subarray has a sum greater than 100. Hence, the answer is 0.

class Solution:
    def smallestSubWithSum(self, arr, x):
        # code here 
        #Variable-Size Sliding Window pattern!
        n=len(arr)
        min_len=float('inf')
        curr_sum=0
        left=0
        #1.Expand the window by adding the right element
        for right in range(n):
            curr_sum+=arr[right]
            # 2. Shrink the window from the left as long as sum > x
            while curr_sum>x:
                min_len=min(min_len,right-left+1)
                curr_sum-=arr[left]
                left+=1
        # 3. If min_len never changed, no valid subarray existed
        return 0 if min_len == float('inf') else min_len
    #Yes, you are right! right - left + 1 is the standard formula to calculate the exact length of any sliding window (when both left and right pointers are included in the window).
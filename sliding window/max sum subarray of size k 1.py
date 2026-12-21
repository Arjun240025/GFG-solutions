# Max Sum Subarray of Size K
# Solved
# Difficulty: EasyAccuracy: 49.6%Submissions: 361K+Points: 2
# Given an array of integers arr[]  and a number k. Return the maximum sum of a subarray of size k.

# Note: A subarray is a contiguous part of any given array.

# Examples:

# Input: arr[] = [100, 200, 300, 400], k = 2
# Output: 700
# Explanation: arr2 + arr3 = 700, which is maximum.
# Input: arr[] = [1, 4, 2, 10, 23, 3, 1, 0, 20], k = 4
# Output: 39
# Explanation: arr1 + arr2 + arr3 + arr4 = 39, which is maximum.
# Input: arr[] = [100, 200, 300, 400], k = 1
# Output: 400
# Explanation: arr3 = 400, which is maximum.

class Solution:
    def maxSubarraySum(self, arr, k):
        # code here 
        window_sum=sum(arr[:k])
        max_sum=window_sum#initializeeze the max sum to the first accuired iwndow_sum
        for i in range(k,len(arr)):
            window_sum+=arr[i]-arr[i-k]#arr[i]=new upcoming element and arr[i-k]=old removing from the window element
            max_sum=max(max_sum,window_sum)
        return max_sum
# Longest subarray having sum of elements atmost K
# Last Updated :
# 3 Oct, 2024
# Given an array arr[] of size N and an integer K, the task is to find the length of the largest subarray having the sum of its elements at most K, where K > 0.

# Examples: 

# Input: arr[] = {1, 2, 1, 0, 1, 1, 0}, k = 4
# Output: 5
# Explanation: {1, 2, 1} => sum = 4, length = 3 {1, 2, 1, 0}, {2, 1, 0, 1} => sum = 4, length = 4 {1, 0, 1, 1, 0} =>5 sum = 3, length = 5

# Input: 8, 2, 4, 0, 1, 1, 0, K = 9
# Output: 6

# Function to find the length of the largest subarray
# having sum at most k.

# i coudln't solve this in gfg it is not available but th epython soln is available in the gfg so i pasted it for reference
def atMostSum(arr, k):
    res = 0

    for i in range(len(arr)):
        
        # Find current sum (between i and j)
        curr = 0
        for j in range(i, len(arr)):
            curr += arr[j]

            if curr <= k:
                res = max(res, j - i + 1)
            else:
                break

    return res
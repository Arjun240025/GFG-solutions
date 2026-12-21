# First Negative in Windows of Size K
# Solved
# Difficulty: MediumAccuracy: 48.61%Submissions: 261K+Points: 4Average Time: 15m
# Given an array arr[]  and a positive integer k, find the first negative integer for each and every window(contiguous subarray) of size k.

# Note: If a window does not contain a negative integer, then return 0 for that window.

# Examples:

# Input: arr[] = [-8, 2, 3, -6, 10] , k = 2
# Output: [-8, 0, -6, -6]
# Explanation:
# Window [-8, 2] First negative integer is -8.
# Window [2, 3] No negative integers, output is 0.
# Window [3, -6] First negative integer is -6.
# Window [-6, 10] First negative integer is -6.
# Input: arr[] = [12, -1, -7, 8, -15, 30, 16, 28] , k = 3
# Output: [-1, -1, -7, -15, -15, 0] 
# Explanation:
# Window [12, -1, -7] First negative integer is -1.
# Window [-1, -7, 8] First negative integer is -1.
# Window [-7, 8, -15] First negative integer is -7.
# Window [8, -15, 30] First negative integer is -15.
# Window [-15, 30, 16] First negative integer is -15.
# Window [30, 16, 28] No negative integers, output is 0.


class Solution:
    def firstNegInt(self, arr: list[int], k: int) -> list[int]:
        res = []
        n = len(arr)
        first_neg_idx = 0  # Pointer to track the index of the first negative element

        # 'i' is the ending index of the current window [i - k + 1 ... i]
        for i in range(k - 1, n):
            start = i - k + 1  # Starting index of the current window

            # Move first_neg_idx forward until it is inside the window AND negative
            while first_neg_idx < i and (first_neg_idx < start or arr[first_neg_idx] >= 0):# Advance pointer until it's inside the window and negative
                first_neg_idx += 1

            # Check if the element at first_neg_idx is negative
            if arr[first_neg_idx] < 0:
                res.append(arr[first_neg_idx])
            else:
                res.append(0)

        return res
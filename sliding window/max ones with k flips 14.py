# Max Consecutive 1's with K Flips
# Solved
# Difficulty: MediumAccuracy: 39.46%Submissions: 110K+Points: 4Average Time: 20m
# Given a binary array arr[] containing only 0s and 1s and an integer k, you are allowed to flip at most k 0s to 1s. Find the maximum number of consecutive 1's that can be obtained in the array after performing the operation at most k times.

# Examples:

# Input: arr[] = [1, 0, 1], k = 1
# Output: 3
# Explanation: By flipping the zero at index 1, we get the longest subarray from index 0 to 2 containing all 1’s.
# Input: arr[] = [1, 0, 0, 1, 0, 1, 0, 1], k = 2
# Output: 5
# Explanation: By flipping the zeroes at indices 4 and 6, we get the longest subarray from index 3 to 7 containing all 1’s.
# Input: arr[] = [1, 1], k = 2
# Output: 2
# Explanation: Since the array is already having the max consecutive 1's, hence we dont need to perform any operation. Hence the answer is 2.

class Solution:
    def maxOnes(self, arr, k):
        left = 0      # Left pointer of the sliding window
        zeros = 0     # Number of 0s (flips used) inside the current window
        max_len = 0   # Longest valid window of consecutive 1s found so far

        # Expand the window by moving the right pointer across arr
        for right in range(len(arr)):
            # If the incoming element is 0, we need to flip it
            if arr[right] == 0:
                zeros += 1

            # If we flipped more than k zeros, shrink the window from the left
            while zeros > k:
                if arr[left] == 0:
                    zeros -= 1  # Remove the flipped zero from our count
                left += 1       # Move left pointer forward

            # Update the maximum valid window length
            max_len = max(max_len, right - left + 1)

        return max_len
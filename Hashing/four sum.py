# Check for 4 Sum
# Solved
# Difficulty: EasyAccuracy: 22.55%Submissions: 67K+Points: 2
# Given an integer array arr[] and an integer x, determine whether there exist four distinct elements in the array whose sum is equal to x.

# Return true if such four elements exist. Otherwise, return false.

# Examples:

# Input: arr[] = [1, 5, 1, 0, 6, 0], x = 7
# Output: true
# Explanation: The four elements 1, 5, 1, 0 have a sum equal to 7.
# Input: arr[] = [1, 2, 3, 4, 5], x = 50
# Output: false
# Explanation: No combination of four distinct elements has a sum equal to 50.

#two pointer approach is time complexity is high 
#for four sum use hashing!!!
class Solution:
    def fourSum(self, arr: list[int], x: int) -> bool:
        n = len(arr)
        pair_sums = set()

        for j in range(1, n - 1):

            # Check pairs using j and k
            for k in range(j + 1, n):
                need = x - arr[j] - arr[k]

                if need in pair_sums:
                    return True

            # Store sums of pairs before j
            for i in range(j):
                pair_sums.add(arr[i] + arr[j])

        return False

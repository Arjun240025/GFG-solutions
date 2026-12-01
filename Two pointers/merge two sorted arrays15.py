# Merge Without Extra Space
# Solved
# Difficulty: MediumAccuracy: 32.01%Submissions: 350K+Points: 4Average Time: 20m
# Given two sorted arrays a[] and b[] of size n and m respectively, the task is to merge them in sorted order without using any extra space. Modify a[] so that it contains the first n elements and modify b[] so that it contains the last m elements.

# Examples:

# Input: a[] = [2, 4, 7, 10], b[] = [2, 3]
# Output: a[] = [2, 2, 3, 4], b[] = [7, 10]
# Explanation: After merging the two non-decreasing arrays, we get, [2, 2, 3, 4, 7, 10]
# Input: a[] = [1, 5, 9, 10, 15, 20], b[] = [2, 3, 8, 13]
# Output: a[] = [1, 2, 3, 5, 8, 9], b[] = [10, 13, 15, 20]
# Explanation: After merging two sorted arrays we get [1, 2, 3, 5, 8, 9, 10, 13, 15, 20].
# Input: a[] = [0, 1], b[] = [2, 3]
# Output: a[] = [0, 1], b[] = [2, 3]
# Explanation: After merging two sorted arrays we get [0, 1, 2, 3].

class Solution:
    def mergeArrays(self, a, b):
        i = len(a) - 1
        j = 0

        while i >= 0 and j < len(b):      # 1. i >= 0 (not i <= 0)
            if a[i] > b[j]:
                a[i], b[j] = b[j], a[i]
                i -= 1
                j += 1
            else:                         # 2. break inside else:
                break

        a.sort()                          # 3. Add parentheses ()
        b.sort()
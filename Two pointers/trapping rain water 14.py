# Trapping Rain Water
# Solved
# Difficulty: HardAccuracy: 33.14%Submissions: 539K+Points: 8Average Time: 20m
# Given an array arr[] with non-negative integers representing the height of blocks. If the width of each block is 1, compute how much water can be trapped between the blocks during the rainy season. 

# Examples:

# Input: arr[] = [3, 0, 1, 0, 4, 0, 2]
# Output: 10
# Explanation: Total water trapped = 0 + 3 + 2 + 3 + 0 + 2 + 0 = 10 units.

# Input: arr[] = [3, 0, 2, 0, 4]
# Output: 7
# Explanation: Total water trapped = 0 + 3 + 1 + 3 + 0 = 7 units.
# Input: arr[] = [1, 2, 3, 4]
# Output: 0
# Explanation: We cannot trap water as there is no height bound on both sides.
# Input: arr[] = [2, 1, 5, 3, 1, 0, 4]
# Output: 9
# Explanation: Total water trapped = 0 + 1 + 0 + 1 + 3 + 4 + 0 = 9 units.

class Solution:
    def maxWater(self, arr):
        # code here
        left=0
        right=len(arr)-1
        left_max=0
        right_max=0
        total_area=0
        while left<right:
            if arr[left]<=arr[right]:
                if arr[left]>=left_max:
                    left_max=arr[left]
                else:
                    total_area+=left_max-arr[left]
                left+=1
            else:
                if arr[right]>=right_max:
                    right_max=arr[right]
                else:
                    total_area+=right_max - arr[right]
                right-=1
        return total_area
        
# Left Side Branch (arr[left] <= arr[right])
# if arr[left] <= arr[right]: — The left block is shorter than or equal to the right block. Since there is already a wall at right at least as tall as arr[left], water on the left side won't spill out the right; it only depends on left_max.

# if arr[left] >= left_max: — Checks if the current left block is the tallest seen so far from the left.

# left_max = arr[left] — Updates left_max to this new taller wall. No water can sit on top of a new peak.

# else: — Runs when the current block is shorter than left_max (forming a dip).

# total_water += left_max - arr[left] — Adds the water trapped above this block (water surface height left_max minus block height arr[left]).

# left += 1 — Moves the left pointer one step inward to check the next block.

# Right Side Branch (arr[left] > arr[right])
# else: — Runs when arr[right] is strictly shorter than arr[left]. Now arr[left] acts as a guaranteed tall boundary on the left, so water at right only depends on right_max.

# if arr[right] >= right_max: — Checks if the current right block is the tallest seen so far from the right.

# right_max = arr[right] — Updates right_max to this new taller wall (0 water trapped here).

# else: — Runs when the current block is shorter than right_max.

# total_water += right_max - arr[right] — Adds the water trapped above this right block.

# right -= 1 — Moves the right pointer one step inward.
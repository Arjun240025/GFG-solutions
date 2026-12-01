# 977. Squares of a Sorted Array
# Solved
# Easy
# Topics
# premium lock icon
# Companies
# Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

 

# Example 1:

# Input: nums = [-4,-1,0,3,10]
# Output: [0,1,9,16,100]
# Explanation: After squaring, the array becomes [16,1,0,9,100].
# After sorting, it becomes [0,1,9,16,100].
# Example 2:

# Input: nums = [-7,-3,2,3,11]
# Output: [4,9,9,49,121]
 

# Constraints:

# 1 <= nums.length <= 104
# -104 <= nums[i] <= 104
# nums is sorted in non-decreasing order.

#brute force approach
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        # nums.sort()
        for i in range(len(nums)):
            nums[i]=nums[i]**2
        nums.sort()
        return nums
        

#two pointer approach(consider this always!)
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n=len(nums)#total length
        result=[0]*n#creates a new list named result stores  0 0 0 0 0
        left=0
        right=n-1
        pos=n-1#assign pos=last element
        while left<=right:
            left_sq=nums[left]**2
            right_sq=nums[right]**2
            
            if left_sq>right_sq:
                result[pos]=left_sq
                left+=1
            else:
                result[pos]=right_sq
                right-=1
            pos-=1
        return result
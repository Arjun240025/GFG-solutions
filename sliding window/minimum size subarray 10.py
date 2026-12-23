# 209. Minimum Size Subarray Sum
# Solved
# Medium
# Topics
# premium lock icon
# Companies
# Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.

 

# Example 1:

# Input: target = 7, nums = [2,3,1,2,4,3]
# Output: 2
# Explanation: The subarray [4,3] has the minimal length under the problem constraint.
# Example 2:

# Input: target = 4, nums = [1,4,4]
# Output: 1
# Example 3:

# Input: target = 11, nums = [1,1,1,1,1,1,1,1]
# Output: 0

#it is similar to smallest sum subarray6.py also leetcode 209
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n=len(nums)
        min_len=float('inf')
        curr_sum=0
        left=0
        
        for right in range(n):
            curr_sum+=nums[right]

            while curr_sum>=target:#this changes (>=)
                min_len=min(min_len,right-left+1)
                curr_sum-=nums[left]
                left+=1
        return 0 if min_len==float('inf') else min_len
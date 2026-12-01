# Triplet Sum in Array
# Solved
# Difficulty: MediumAccuracy: 35.0%Submissions: 397K+Points: 4Average Time: 15m
# Given an array arr[] and an integer target, determine if there exists a triplet in the array whose sum equals the given target.

# Return true if such a triplet exists, otherwise, return false.

# Examples: 

# Input: arr[] = [1, 4, 45, 6, 10, 8], target = 13
# Output: true 
# Explanation: The triplet {1, 4, 8} sums up to 13.
# Input: arr[] = [1, 2, 4, 3, 6, 7], target = 10
# Output: true 
# Explanation: The triplets {1, 3, 6} and {1, 2, 7} both sum to 10. 
# Input: arr[] = [40, 20, 10, 3, 6, 7], target = 24
# Output: false 
# Explanation: No triplet in the array sums to 24.

class Solution:
    def hasTripletSum(self, arr, target):
        # Code Here
        arr.sort()
        for i in range(len(arr)-2):#first element to add
            left=i+1#second element since the first element is i
            right=len(arr)-1#last element or the third element
            
            while left<right:
                total = arr[i]+arr[left]+arr[right]
                
                if total == target:
                    return True
                elif total <target:
                    left+=1
                else:
                    right-=1
        return False
        
        # 3. How do you identify whether sorting is needed?
        # Remember these rules:
        # Rule 1: Two pointers based on sum

        # If you need to move left or right depending on whether the sum is greater or smaller than the target, sorting is generally needed.

        # Rule 2: Hashing

        # If you're using a dictionary or set to find elements, sorting is generally unnecessary.

        # Rule 3: Already sorted input

        # If the problem says the array is sorted, don't sort it again.
        
        
#         1. Problems where sorting is useful or necessary
# 		Problem	Should we sort?	Reason
# 		Two Sum (Two Pointers)	Yes	Move pointers based on sum
# 		Two Sum II (Sorted Array)	No	Array is already sorted
# 		Triplet Sum	Yes	Fix one element and find the other two
# 		4Sum	Yes	Use sorting and two pointers
# 		Pair with Given Sum	Yes, for two pointers	Compare smallest and largest
# 		3Sum	Yes	Find triplets efficiently
# 		Merge Intervals	Yes	Arrange intervals by starting point





# 15. 3Sum
# Solved
# Medium
# Topics
# premium lock icon
# Companies
# Hint
# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

# Notice that the solution set must not contain duplicate triplets.

 

# Example 1:

# Input: nums = [-1,0,1,2,-1,-4]
# Output: [[-1,-1,2],[-1,0,1]]
# Explanation: 
# nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
# nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
# nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
# The distinct triplets are [-1,0,1] and [-1,-1,2].
# Notice that the order of the output and the order of the triplets does not matter.
# Example 2:

# Input: nums = [0,1,1]
# Output: []
# Explanation: The only possible triplet does not sum up to 0.

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result=[]
        n=len(nums)
        for i in range(n-2):
            if nums[i]>0:#cause if all values of num are greater than 0 then no sum can  become absolute zero
                break
            if i>0 and nums[i]==nums[i-1]:## Skip duplicate values for the first element
                continue
            left=i+1
            right=n-1

            while left<right:
                total=nums[i]+nums[left]+nums[right]

                if total < 0:
                    left+=1
                elif total >0:
                    right-=1
                else:
                    result.append([nums[i],nums[left],nums[right]])
## Skip duplicate values for the second and third elements
                    while left<right and nums[left]==nums[left+1]:
                        left+=1
                    while left<right and nums[right]==nums[right-1]:
                        right-=1
                    left+=1
                    right-=1
        return result        


        
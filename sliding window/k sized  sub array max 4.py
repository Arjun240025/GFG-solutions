# K Sized Subarray Maximum
# Difficulty: MediumAccuracy: 26.04%Submissions: 495K+Points: 4
# Given an array arr[] of positive integers and an integer k. Find the maximum value for each contiguous subarray of size k.

# Return an array of maximum values corresponding to each contiguous subarray.

# Examples:

# Input: arr[] = [1, 2, 3, 1, 4, 5, 2, 3, 6], k = 3
# Output: [3, 3, 4, 5, 5, 5, 6]
# Explanation: 
# 1st contiguous subarray [1, 2, 3], max = 3
# 2nd contiguous subarray [2, 3, 1], max = 3
# 3rd contiguous subarray [3, 1, 4], max = 4
# 4th contiguous subarray [1, 4, 5], max = 5
# 5th contiguous subarray [4, 5, 2], max = 5
# 6th contiguous subarray [5, 2, 3], max = 5
# 7th contiguous subarray [2, 3, 6], max = 6
# Input: arr[] = [5, 1, 3, 4, 2], k = 1
# Output: [5, 1, 3, 4, 2]
# Explanation: When k = 1, each element in the array is its own subarray, so the output is simply the same array

#not optimized solution
class Solution:
    def maxOfSubarrays(self, arr, k):
        res = []  # Store the maximum of each window

        # Take the max of the first window
        res.append(max(arr[:k]))

        # Slide the window from index k to the end
        for i in range(k, len(arr)):
            window = arr[i - k + 1 : i + 1]  # Current window of size k
            res.append(max(window))          # Append the max of the current window

        return res  # Return the list of maximums

#optimized solution
from collections import deque
class Solution:
    def maxOfSubarrays(self, arr, k):
        # code here
        dq=deque()
        res=[]
        for i in range(len(arr)):
             #1 Part 1 (Front/Left): "Are you too old (outside the window)?" $\rightarrow$ popleft()
             if dq and  dq[0]<=i-k:
                 dq.popleft()
             
             #2 Part 2 (Back/Right): "Are you too small compared to the new element arr[i]?" $\rightarrow$ pop()
             while dq and arr[dq[-1]]<=arr[i]:
                 dq.pop()
             dq.append(i)
             
             #3 Part 3 (Record): "Is the window full size (k) yet?" $\rightarrow$ res.append(arr[dq[0]])
             if i>=k-1:
                 res.append(arr[dq[0]])
        return res
    
    
    # The code slides a window of size k across the array from left to right and finds the biggest number in every window without re-checking the same numbers over and over.

    # To do this fast, it uses a waiting list (dq) that keeps the indices of possible winners sorted from biggest at the front to smallest at the back.

    # At every step in the loop, it does three simple things:

    # Remove expired numbers (from the front): If the number at the very front has fallen out of the left side of the current window, kick it out—even if it was huge, it's too old to count anymore.

    # Remove weaker numbers (from the back): Look at the new number coming in. Any smaller (or equal) numbers waiting at the back can never win now, so kick them out and add the new number's index to the back.

    # Save the winner: Once the first full window of size k is formed, simply grab the number at the very front of the list (arr[dq[0]])—since it is guaranteed to be the biggest one inside the current window—and add it to your result list (res).
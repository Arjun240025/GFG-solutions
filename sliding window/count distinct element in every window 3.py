# Count Distinct Elements in Every Window
# Solved
# Difficulty: MediumAccuracy: 41.83%Submissions: 196K+Points: 4Average Time: 20m
# Given an integer array arr[] and a number k. Find the count of distinct elements in every window of size k in the array.

# Examples:

# Input: arr[] = [1, 2, 1, 3, 4, 2, 3], k = 4
# Output: [3, 4, 4, 3]
# Explanation:
# First window is [1, 2, 1, 3], count of distinct numbers is 3.
# Second window is [2, 1, 3, 4] count of distinct numbers is 4.
# Third window is [1, 3, 4, 2] count of distinct numbers is 4.
# Fourth window is [3, 4, 2, 3] count of distinct numbers is 3.
# Input: arr[] = [4, 1, 1], k = 2
# Output: [2, 1]
# Explanation:
# First window is [4, 1], count of distinct numbers is 2.
# Second window is [1, 1], count of distinct numbers is 1.
# Input: arr[] = [1, 1, 1, 1, 1], k = 3
# Output: [1, 1, 1]
# Explanation: Every window of size 3 in the array [1, 1, 1, 1, 1], contains only the element 1, so the number of distinct elements in each window is 1.

class Solution:
    def countDistinct(self, arr, k):
        # code here
        freq={}
        res=[]
        for i in range(k):#first window size k
            freq[arr[i]]=freq.get(arr[i],0)+1
        res.append(len(freq))
        
        for i in range(k,len(arr)):#slide wimdow size as per need
            freq[arr[i-k]]-=1
            
            if freq[arr[i-k]]==0:
                del freq[arr[i-k]]
            
            freq[arr[i]]=freq.get(arr[i],0)+1
            
            res.append(len(freq))
        return res
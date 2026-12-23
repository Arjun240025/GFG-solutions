# Longest Substring with K Uniques
# Solved
# Difficulty: MediumAccuracy: 34.65%Submissions: 357K+Points: 4
# You are given a string s consisting only lowercase alphabets and an integer k. Your task is to find the length of the longest substring that contains exactly k distinct characters.

# Note : If no such substring exists, return -1. 

# Examples:

# Input: s = "aabacbebebe", k = 3
# Output: 7
# Explanation: The longest substring with exactly 3 distinct characters is "cbebebe", which includes 'c', 'b', and 'e'.
# Input: s = "aaaa", k = 2
# Output: -1
# Explanation: There's no substring with 2 distinct characters.
# Input: s = "aabaaab", k = 2
# Output: 7
# Explanation: The entire string "aabaaab" has exactly 2 unique characters 'a' and 'b', making it the longest valid substring.

class Solution:
    def longestKSubstr(self, s, k):
        # code here
        
        freq={}
        max_len=-1
        left=0
        # 1. Expand window by adding s[right]
        for right in range(len(s)):
            char=s[right]
            freq[char]=freq.get(char,0)+1
        # 2. Shrink window from the left if we have more than k unique characters
            while len(freq)>k:
                left_char=s[left]
                freq[left_char]-=1
                if freq[left_char]==0:
                    del freq[left_char]
                left+=1
            # 3. Record length ONLY when we have EXACTLY k unique characters
            if len(freq)==k:
                max_len=max(max_len,right-left+1)
        return max_len
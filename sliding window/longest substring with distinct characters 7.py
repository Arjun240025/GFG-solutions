# Longest Substring with Distinct Characters
# Solved
# Difficulty: MediumAccuracy: 31.32%Submissions: 276K+Points: 4
# Given a string s, find the length of the longest substring with all distinct characters. 

# Examples:

# Input: s = "geeksforgeeks"
# Output: 7
# Explanation: "eksforg" is the longest substring with all distinct characters.
# Input: s = "aaa"
# Output: 1
# Explanation: "a" is the longest substring with all distinct characters.
# Input: s = "abcdefabcbb"
# Output: 6
# Explanation: The longest substring with all distinct characters is "abcdef", which has a length of 6.

class Solution:
    def longestUniqueSubstr(self, s):
        # code here
        max_len=0
        char_set=set()# Stores unique characters currently inside the window
        left=0
        for right in range(len(s)):
            # 1. If s[right] is a duplicate, shrink window from the left until it's removed
            while s[right] in char_set:
                char_set.remove(s[left])
                left+=1
            # 2. Add the current character to the window
            char_set.add(s[right])
            # 3. Update the maximum length using our window length formula
            max_len=max(max_len,right-left+1)
            
        return max_len
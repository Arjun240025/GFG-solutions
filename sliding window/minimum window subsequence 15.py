# Minimum Window Subsequence
# Solved
# Difficulty: MediumAccuracy: 49.43%Submissions: 39K+Points: 4Average Time: 45m
# You are given two strings, s1 and s2. Your task is to find the smallest substring in s1 such that s2 appears as a subsequence within that substring.

# The characters of s2 must appear in the same sequence within the substring of s1.
# If there are multiple valid substrings of the same minimum length, return the one that appears first in s1.
# If no such substring exists, return an empty string.
# Note: Both the strings contain only lowercase english letters.

# Examples:

# Input: s1 = "geeksforgeeks", s2 = "eksrg"
# Output: "eksforg"
# Explanation: "eksforg" satisfies all required conditions. s2 is its subsequence and it is smallest and leftmost among all possible valid substrings of s1.
# Input: s1 = "abcdebdde", s2 = "bde" 
# Output: "bcde"
# Explanation:  "bcde" and "bdde" are two substring of s1 where s2 occurs as subsequence but "bcde" occur first so we return that.
# Input: s1 = "ad", s2 = "b" 
# Output: ""
# Explanation: There is no substring exists.

#two pointer approach(not a sliding window approach)

class Solution:
    def minWindow(self, s1, s2):
        n, m = len(s1), len(s2)
        min_len = float('inf')
        start_idx = -1

        i = 0
        j = 0

        # Keep scanning as long as we haven't walked past the end of s1
        while i < n:
            # Check if the current character in s1 matches the next character we need from s2
            if s1[i] == s2[j]:
                j += 1

                # We just matched the entire s2 string in order, so we found a valid window ending at i
                if j == m:
                    end = i
                    j -= 1

                    # Walk backward from 'end' to shrink the window and find the tightest possible 'start'
                    while j >= 0:
                        if s1[i] == s2[j]:
                            j -= 1
                        i -= 1

                    start = i + 1
                    window_len = end - start + 1

                    # Update the best window only if this one is strictly shorter (keeps the leftmost on a tie)
                    if window_len < min_len:
                        min_len = window_len
                        start_idx = start

                    j = 0
                    i = start + 1
                    # Skip the 'i += 1' below so the next iteration starts right at 'start + 1' instead of skipping it
                    continue

            i += 1

        return "" if start_idx == -1 else s1[start_idx : start_idx + min_len]
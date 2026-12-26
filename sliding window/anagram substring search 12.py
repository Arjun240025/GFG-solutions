# Anagram Substring Search (Or Search for all permutations)
# Last Updated :
# 23 Jul, 2025
# Given a text txt and a pattern pat of size n and m respectively, the task is to find all occurrences of pat and its permutations (or anagrams) in txt. You may assume n > m.

# Examples: 

# Input: txt = "BACDGABCDA",  pat = "ABCD"
# Output: [0, 5, 6]
# Explanation: "BACD" is at 0, "ABCD" at 5 and "BCDA" at 6

# Input: txt = "AAABABAA", pat = "AABA"   
# Output:  [0, 1, 4]
# Explanation: "AAAB" is at 0, "AABA" at 5 and "ABAA" at 6

class Solution:
    def search(self, pat, txt):
        # 1. Get the lengths of the text (n) and pattern (m)
        n = len(txt)
        m = len(pat)

        # If pattern is longer than text, no anagram can exist
        if m > n:
            return []

        pat_count = {}     # Frequency map for the pattern
        window_count = {}  # Frequency map for the current sliding window in txt
        res = []           # List to store starting indices of all matching anagrams

        # 2. Build frequency maps for pat and the very first window of size m in txt
        for i in range(m):
            pat_count[pat[i]] = pat_count.get(pat[i], 0) + 1
            window_count[txt[i]] = window_count.get(txt[i], 0) + 1

        # 3. Check if the first window (starting at index 0) is an anagram of pat
        if window_count == pat_count:
            res.append(0)

        # 4. Slide the fixed-size window across the rest of txt
        for i in range(m, n):
            # Add the new incoming character on the right side of the window
            right_char = txt[i]
            window_count[right_char] = window_count.get(right_char, 0) + 1

            # Remove the outgoing character on the left side of the window
            left_char = txt[i - m]
            window_count[left_char] -= 1

            # If its count hits 0, delete the key so dictionary comparison (==) stays accurate
            if window_count[left_char] == 0:
                del window_count[left_char]

            # If both frequency maps match, record the starting index of this window
            if window_count == pat_count:
                res.append(i - m + 1)

        return res
# Smallest Window with All
# Solved
# Difficulty: HardAccuracy: 30.19%Submissions: 212K+Points: 8Average Time: 30m
# Given two strings s and p, find the smallest substring in s consisting of all the characters (including duplicates) of the string p.

# Return empty string in case no such substring is present. 
# If there are multiple such substring of the same length found, return the one with the least starting index.
# Examples:

# Input: s = "timetopractice", p = "toc"
# Output: "toprac"
# Explanation: "toprac" is the smallest substring in which "toc" can be found.
# Input: s = "zoomlazapzo", p = "oza"
# Output: "apzo"
# Explanation: "apzo" is the smallest substring in which "oza" can be found.
# Input: s = "zoom", p = "zooe"
# Output: ""
# Explanation: No substring is present containing all characters of p.

class Solution:
    def minWindow(self, s, p):
        # 1. Edge case: if s or p is empty, or p is longer than s, no valid window exists
        if not s or not p or len(p) > len(s):
            return ""

        # 2. Build the frequency map ("shopping list") for target string p
        need_map = {}
        for char in p:
            need_map[char] = need_map.get(char, 0) + 1  # Add 1 to the count of char (default 0)

        # 3. Initialize window trackers
        window_map = {}         # Tracks character counts currently inside our sliding window
        have = 0                # Number of unique characters from p whose required count is met
        need = len(need_map)    # Total unique characters from p we need to satisfy

        min_len = float('inf')  # Start with infinity so any valid window length is smaller
        res = (-1, -1)          # Stores (start, end) indices of the smallest valid window
        left = 0                # Left pointer (start of the sliding window)

        # 4. Expand the window by moving the right pointer across string s
        for right in range(len(s)):
            char = s[right]                                 # Incoming character on the right
            window_map[char] = window_map.get(char, 0) + 1  # Add incoming char to window_map

            # If this char is needed AND we just hit its exact required count, increment 'have'
            if char in need_map and window_map[char] == need_map[char]:
                have += 1

            # 5. Shrink the window from the left while it still contains all characters of p
            while have == need:
                # If this valid window is strictly shorter than our best, update best length & indices
                if (right - left + 1) < min_len:
                    min_len = right - left + 1
                    res = (left, right)

                # Remove the leftmost character from the window
                left_char = s[left]
                window_map[left_char] -= 1

                # If removing left_char drops its count below what p needs, window is no longer valid
                if left_char in need_map and window_map[left_char] < need_map[left_char]:
                    have -= 1

                left += 1  # Move left pointer forward to shrink the window

        # 6. Unpack saved indices and return the substring (or "" if no valid window was found)
        l, r = res
        return s[l : r + 1] if min_len != float('inf') else ""
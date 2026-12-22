# Count Occurences of Anagrams
# Solved
# Difficulty: MediumAccuracy: 48.09%Submissions: 117K+Points: 4
# Given a word pat and a text txt. Return the count of the occurrences of anagrams of the word in the text.

# Example 1:

# Input: txt = "forxxorfxdofr", pat = "for"
# Output: 3
# Explanation: for, orf and ofr appears in the txt, hence answer is 3.
# Input: txt = "aabaabaa", pat = "aaba"
# Output: 4
# Explanation: aaba is present 4 times in txt.

class Solution:

    def search(self, pat, txt):
        # code here
        k = len(pat)
        n = len(txt)
        if k > n:  # if k is shorter than given word return 0 (no need to count)
            return 0
        pat_count = [0] * 26  # initialize list
        win_count = [0] * 26  # initialize list

        for i in range(k):
            pat_count[ord(pat[i]) - ord('a')] += 1  # Using Ascii characters a is standard has a value 0f 97(subtacting from i pus it in 0- indexed spacing in the list)
            win_count[ord(txt[i]) - ord('a')] += 1  # same for the txt list

            if pat_count == win_count:  # f equals count+=1
                ans = 1
            else:
                ans = 0

        for i in range(k, n):  # move the sliding window
            win_count[ord(txt[i]) - ord('a')] += 1
            win_count[ord(txt[i - k]) - ord('a')] -= 1

            if pat_count == win_count:
                ans += 1
        return ans
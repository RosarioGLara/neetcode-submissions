class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return true if both are anagrams

        # Approach:
        # let's check their length

        if len(s) != len(t):
            return False

        # now we must check that both have the same number of characters.

        count_s = {}
        count_t = {}
        for i in range(len(s)):
            count_s[s[i]] = count_s.get(s[i], 0) + 1
            count_t[t[i]] = count_t.get(t[i], 0) + 1

        return count_s == count_t
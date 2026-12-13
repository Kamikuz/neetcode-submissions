class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        exists = set()
        l = 0
        res = 0
        for curr in range(len(s)):
            while s[curr] in exists:
                exists.remove(s[l])
                l += 1
            exists.add(s[curr])
            res = max(res, curr - l + 1)
        return res
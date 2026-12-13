class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        existing = [0] * 26

        for i in range(len(s)):
            existing[ord(s[i]) - ord('a')] += 1
            existing[ord(t[i]) - ord('a')] -= 1
        
        for v in existing:
            if v != 0:
                return False
        
        return True


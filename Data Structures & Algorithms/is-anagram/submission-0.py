class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if s == t:
            return True
        if len(s) != len(t):
            return False

        s_sorted = sorted(s)
        t_sorted = sorted(t)

        for i in range(len(s)):
            if s_sorted[i] != t_sorted[i]:
                return False
        
        return True
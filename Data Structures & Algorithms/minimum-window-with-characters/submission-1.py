class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window = defaultdict(int)
        countT = defaultdict(int)

        # count the chars
        for c in t:
            countT[c] += 1

        l = 0
        have, need = 0, len(countT)
        res, resLen = [-1, -1], float("infinity")
        for r in range(len(s)):
            c = s[r]
            window[c] += 1

            if c in countT and window[c] == countT[c]:
                # meet require
                have += 1
            
            while have == need:
                # move left pointer
                if (r-l+1) < resLen:
                    #update the min range
                    res = [l, r]
                    resLen = r - l + 1
                
                # left shift
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                
                #update the left pointer
                l += 1
            
        l, r = res
        return s[l: r + 1] if resLen != float("infinity") else ""


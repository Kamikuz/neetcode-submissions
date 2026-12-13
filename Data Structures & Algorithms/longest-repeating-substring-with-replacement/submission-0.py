class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        res = 0
        count = defaultdict(int)
        
        for r in range(len(s)):
            # add the frequent
            count[s[r]] = count[s[r]] + 1

            # remove the left chars if window invalid
            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1

            # update the max window slide window
            res = max(res, r - l + 1 )
        return res

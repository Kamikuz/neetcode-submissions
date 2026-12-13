class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mp = defaultdict(int)
        res = 0

        for n in nums:
            if not mp[n]:
                mp[n] = mp[n-1] + mp[n + 1] + 1
                res = max(res, mp[n])
                mp[n - mp[n -1]] = mp[n + mp[n+1]] = mp[n]

        return res
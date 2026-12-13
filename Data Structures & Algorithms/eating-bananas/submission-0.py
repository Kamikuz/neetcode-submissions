class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        res = r

        while l <= r:
            k = (l+r)//2

            t = sum([math.ceil(p / k) for p in piles])

            if t <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        return res
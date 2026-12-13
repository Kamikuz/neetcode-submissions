class Solution:
    def maxArea(self, heights: List[int]) -> int:
        size = len(heights)
        
        if size < 2:
            return 0
        elif size == 2:
            return 1 * min(heights[0], heights[1])
        else:
            res = 0
            l, r = 0, size - 1
            while l < r:
                space = (r-l) * min(heights[l], heights[r])
                res = max(space, res)
                if heights[l] < heights[r]:
                    l += 1
                else:
                    r -= 1
            return res



class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        exists = set()
        for c in nums:
            if c in exists:
                return True
            exists.add(c)

        return False
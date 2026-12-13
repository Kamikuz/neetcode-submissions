class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count = len(nums)

        prefix, postfix  = [1 for _ in range(count + 2)] , [1 for _ in range(count + 2)]

        for i in range(1, count + 1):
            prefix[i] = nums[i-1] * prefix[i - 1]
            postfix[-i - 1] = nums[-i] * postfix[-i]

        res = []
        for i in range(count):
            res.append(prefix[i] * postfix[i+2])
        return res

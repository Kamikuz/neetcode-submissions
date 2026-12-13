class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        memo = {}
        for i in range(len(numbers)):
            rest = target - numbers[i]
            if rest in memo:
                return [memo[rest] + 1, i + 1]
            else:
                memo[numbers[i]] = i
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums) - 1

        # 1. Find the pos of the min
        while l < r:
            mid = (l + r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid

        # l is the pivot of the half 
        # 0 ... l - 1  |  l .... len(nums) - 1
        def bin_search(left, right):
            while left <= right:
                mid = (left + right) // 2
                if target == nums[mid]:
                    return mid
                elif nums[mid] > target:
                    right = mid - 1
                else:
                    left = mid + 1
            
            return -1
        res = bin_search(0, l-1)
        return bin_search(l, len(nums) - 1) if res == -1 else res
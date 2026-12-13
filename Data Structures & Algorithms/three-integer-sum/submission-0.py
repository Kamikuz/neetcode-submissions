class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # define the result
        res = []

        # sort the arry first
        nums.sort()

        # now we start to get the first pointer
        for i, a in enumerate(nums):
            if a > 0:
                # stop becuase the least number is positive, no result
                break
            
            # now we need to skip the same numbers
            if i > 0 and a == nums[i-1]:
                continue

            # now set the rest two pointers
            l, r = i + 1, len(nums)-1
            
            # loop start
            while l < r:
                curr = a + nums[l] + nums[r]
                if curr > 0:
                    # to larget, move right pointer to left
                    r -= 1
                elif curr < 0:
                    # too small, move left pointers to right
                    l += 1
                else:
                    # we found the reslut
                    res.append([a, nums[l], nums[r]])
                    # move pointers to find next result
                    l += 1
                    r -= 1
                    # move the l pointer to the next insamile numbers
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
            
        return res



class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        for num in nums:
            # add the frequent counht to the dict
            counts[num] = 1 + counts.get(num, 0)

        # prepare the freqence sort
        freqs = [[] for i in range(len(nums) + 1)]
        for num, freq in counts.items():
            freqs[freq].append(num)

        # output the res
        res = []
        for i in range(len(freqs) - 1, 0 , -1):
            for num in freqs[i]:
                res.append(num)
                if k == len(res):
                    return res

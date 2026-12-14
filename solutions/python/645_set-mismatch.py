class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        # a hashmap with keys 1..n, all values => 0
        hashmap = {i: 0 for i in range(1, n + 1)}
        out = [0, 0]  # [duplicate,missing]
        for a in nums:
            hashmap[a] += 1
        for k, v in hashmap.items():
            if v == 2:
                out[0] = k  # dupe
            if v == 0:
                out[1] = k  # missing
        return out

class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        seen = sorted(nums)
        hashmap = {}
        result = []
        for i in range(len(seen)):
            if seen[i] not in hashmap:
                hashmap[seen[i]] = i
        for j in nums:
            result.append(hashmap[j])
        return result

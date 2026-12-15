class hashmapSolution:
    # Time complexity: O(n)
    # Space complexity: O(n)
    def majorityElement(self, nums: list[int]) -> int:
        most = {nums[0]: 1}
        for i, x in enumerate(nums):
            if x == most:
                nums[x] += 1


class sortedSolution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        return nums[len(nums) // 2]


class boyerMooreVotingSolution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = count = 0
        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count += 1
            else:
                count -= 1
        return candidate

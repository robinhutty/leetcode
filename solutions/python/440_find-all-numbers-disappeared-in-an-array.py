class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        answer = {x: 1 for x in range(1, len(nums) + 1)}
        for num in nums:
            answer[num] -= 1
        return [x for x in answer if answer[x] > 0]

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        # store the negative value at index before the val
        for num in nums:
            i = abs(num) - 1
            nums[i] = -1 * abs(nums[i])
        answer = []
        for i, num in enumerate(nums):
            if num > 0:
                answer.append(i + 1)
        return answer


class hashmapSolution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        answer = {x: 1 for x in range(1, len(nums) + 1)}
        for num in nums:
            answer[num] -= 1
        return [x for x in answer if answer[x] > 0]

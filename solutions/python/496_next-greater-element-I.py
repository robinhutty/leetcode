class hashmapSolution:
    # O(len(nums1) * len(nums2)
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1_hash = {n: i for i, n in enumerate(nums1)}
        answer = [-1] * len(nums1)
        for i in range(len(nums2)):
            if nums2[i] not in nums1_hash:
                continue
            for j in range(i + 1, len(nums2)):
                if nums2[j] > nums2[i]:
                    idx = nums1_hash[nums2[i]]
                    answer[idx] = nums2[j]
                    break
        return answer


class stackSolution:
    # O(len(nums1) + len(nums2)
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1_hash = {n: i for i, n in enumerate(nums1)}
        answer = [-1] * len(nums1)
        stack = []  # stack of all (nums2) values for which the next greater is their next greater
        for i in range(len(nums2)):
            current = nums2[i]
            while stack and current > stack[-1]:
                value = stack.pop()
                idx = nums1_hash[value]
                answer[idx] = current
            if (
                current in nums1_hash
            ):  # no need to push values onto the stack that are not in nums1
                stack.append(current)
        return answer

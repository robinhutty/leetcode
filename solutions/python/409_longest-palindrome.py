from collections import defaultdict


class Solution:
    def longestPalindrome(self, s: str) -> int:
        hashmap = defaultdict(int)
        counter = 0
        for c in s:
            hashmap[c] += 1
            if hashmap[c] % 2 == 0:
                counter += 2
        for v in hashmap.values():
            if v % 2:
                counter += 1
                break
        return counter

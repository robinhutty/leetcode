from collections import defaultdict


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        chars = defaultdict(int)
        required = len(ransomNote)
        if required > len(magazine):
            return False
        for c in ransomNote:
            chars[c] += 1
        for x in magazine:
            if required == 0:
                return True
            if chars[x] > 0:
                chars[x] -= 1
                required -= 1
        return required == 0

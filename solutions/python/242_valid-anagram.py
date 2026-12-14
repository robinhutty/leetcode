class hashmapSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s, count_t = {}, {}
        for i in range(ord("a"), ord("z") + 1):
            count_s[chr(i)] = 0
            count_t[chr(i)] = 0
        for j in range(len(s)):
            count_s[s[j]] += 1
            count_t[t[j]] += 1
        return count_s == count_t


class builtinSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)


class arrayCounterSolution:
    # This
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord("a")] += 1
            count[ord(t[i]) - ord("a")] -= 1

        for x in count:
            if x != 0:
                return False
        return True

class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        n = len(s)
        if n == 1:
            return [0]
        answer = [n] * n
        dist = n
        for i in range(n):
            if s[i] == c:
                dist = 0
            else:
                dist += 1
            answer[i] = dist

        dist = n
        for j in range(n - 1, -1, -1):
            if s[j] == c:
                dist = 0
            else:
                dist += 1
            answer[j] = min(answer[j], dist)
        return answer

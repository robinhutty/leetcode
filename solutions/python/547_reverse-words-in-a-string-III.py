class stringBuiltinSolution:
    def reverseWords(self, s: str) -> str:
        return " ".join([w[::-1] for w in s.split(" ")])


class Solution:
    def reverseWords(self, s: str) -> str:
        arr = list(s)
        answer = []
        stack = []
        for i, c in enumerate(arr):
            if c == " ":
                while stack:
                    answer.append(stack.pop())
                answer.append(c)
            else:
                stack.append(c)
        answer += reversed(stack)
        return "".join(answer)

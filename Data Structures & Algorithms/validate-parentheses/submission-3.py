class Solution:
    def isValid(self, s: str) -> bool:
        openSet = set(["(", "[", "{"])
        paranMap = {"}": "{", ")": "(", "]": "["}
        stack = []

        for c in s:
            if c in paranMap:
                if stack and stack[-1] == paranMap[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return len(stack) == 0
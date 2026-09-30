class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        frame = {
            '}':'{',
            ']':'[',
            ')':'('
        }
        for _ in s:
            if _ in frame:
                if stack and stack[-1] == frame[_]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(_)
        return True if not stack else False


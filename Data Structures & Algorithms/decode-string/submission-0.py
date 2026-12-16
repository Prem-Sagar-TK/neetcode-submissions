class Solution:
    def decodeString(self, s: str) -> str:
        stack = []        # holds (string_before_bracket, repeat_count)
        current = ""
        num = 0
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)      # handles multi-digit numbers
            elif ch == "[":
                stack.append((current, num))  # save where we were
                current, num = "", 0          # start fresh inside brackets
            elif ch == "]":
                prev, k = stack.pop()
                current = prev + current * k  # close this level
            else:
                current += ch
        return current
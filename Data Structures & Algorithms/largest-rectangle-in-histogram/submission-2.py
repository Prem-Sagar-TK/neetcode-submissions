class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        left = [-1] * n    # index of first shorter bar on the left
        right = [n] * n    # index of first shorter bar on the right

        # find first shorter bar on the left
        stack = []
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                left[i] = stack[-1]
            stack.append(i)

        # find first shorter bar on the right
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                right[i] = stack[-1]
            stack.append(i)

        # each bar stretches between its two walls
        best = 0
        for i in range(n):
            width = right[i] - left[i] - 1
            best = max(best, heights[i] * width)
        return best
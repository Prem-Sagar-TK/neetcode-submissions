class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # indices of bars, heights increasing from bottom to top
        max_area = 0
        heights.append(0)  # sentinel: a 0-height bar at the end pops everything left

        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                # the popped bar spans from just after the new stack top up to i - 1
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)

        heights.pop()  # put the input back the way it was
        return max_area
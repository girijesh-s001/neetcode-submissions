class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_a = 0
        for i in range(len(heights)+1):
            if i < len(heights):
                curr = heights[i]
            else:
                curr = 0
            while stack and heights[stack[-1]]>=curr:
                h = heights[stack.pop()]
                if not stack:
                    w = i
                else:
                    w = i - stack[-1] - 1
                max_a = max(max_a, h*w)
            stack.append(i)
        return max_a
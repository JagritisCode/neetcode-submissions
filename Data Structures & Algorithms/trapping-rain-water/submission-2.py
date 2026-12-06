class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        max_left = [0] * n
        max_right = [0] * n
        result = 0

        for i in range(1, n):
            max_left[i] = max(max_left[i-1], height[i-1])

        for i in range(n-2, -1, -1):
            max_right[i] = max(max_right[i+1], height[i+1])

        for i in range(n):
            result += max(0, min(max_left[i], max_right[i]) - height[i])
    
        return result
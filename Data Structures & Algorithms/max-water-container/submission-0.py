class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        max_amount = 0

        while(left < right):
            cur_height = min(height[left], height[right]) 
            max_amount = max(max_amount, (cur_height * (right - left)))

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_amount
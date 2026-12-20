class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix) - 1

        while(top <= bottom):
            mid_row = (top + bottom) // 2
            if target < matrix[mid_row][0]:
                bottom = mid_row - 1
            elif target > matrix[mid_row][-1]:
                top = mid_row + 1
            else:
                break
        
        left = 0
        right = len(matrix[0]) - 1

        while(left <= right):
            mid = (left + right) // 2
            if target == matrix[mid_row][mid]:
                return True
            elif target < matrix[mid_row][mid]:
                right = mid - 1
            else:
                left = mid + 1
        
        return False
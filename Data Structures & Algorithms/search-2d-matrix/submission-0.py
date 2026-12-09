class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        mid = len(matrix) // 2
        if target in matrix[mid]:
            return True
        if len(matrix) == 1:
            return False
        
        elif target < matrix[mid][0]:
            matrix = matrix[:mid]
        else:
            matrix = matrix[mid:]
        
        return self.searchMatrix(matrix, target)

        
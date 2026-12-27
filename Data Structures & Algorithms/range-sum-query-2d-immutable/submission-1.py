from typing import List

class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        # Initialize the integral matrix using the precomputation helper
        self.integral_matrix = self.__precomputeIntegralMatrix(matrix)
    
    def __precomputeIntegralMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
        if not matrix or not matrix[0]:
            return [[]]
            
        num_rows, num_cols = len(matrix), len(matrix[0])
        # Create a matrix with an extra row and column of zeros to handle boundaries easily
        # Size: (num_rows + 1) x (num_cols + 1)
        integral_matrix = [[0] * (num_cols + 1) for _ in range(num_rows + 1)]
        
        for i in range(1, num_rows + 1):
            for j in range(1, num_cols + 1):
                # Inclusion-Exclusion Principle for precomputation:
                # Add top and left prefix sums, subtract the diagonal (added twice), 
                # and add the current cell value from the original matrix.
                integral_matrix[i][j] = (integral_matrix[i-1][j] + 
                                         integral_matrix[i][j-1] - 
                                         integral_matrix[i-1][j-1] + 
                                         matrix[i-1][j-1])
        return integral_matrix

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # Shift indices to match the 1-indexed integral_matrix
        # r2 and c2 are inclusive, so we use +1
        # r1 and c1 must be decremented by 1 to exclude the area before the region starts
        r1, c1, r2, c2 = row1, col1, row2 + 1, col2 + 1
        
        # Inclusion-Exclusion Principle to calculate the sum of the sub-rectangle:
        # Total area (0,0 to r2,c2) - Top part - Left part + Diagonal overlap (subtracted twice)
        computed_value = (self.integral_matrix[r2][c2] - 
                          self.integral_matrix[r1][c2] - 
                          self.integral_matrix[r2][c1] + 
                          self.integral_matrix[r1][c1])
        
        return computed_value
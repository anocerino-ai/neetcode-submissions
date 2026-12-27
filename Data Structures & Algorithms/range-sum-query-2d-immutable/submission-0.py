from typing import List

class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        # Corretto il nome del metodo per corrispondere alla definizione sotto
        self.integral_matrix = self.__precomputeIntegralMatrix(matrix)
    
    def __precomputeIntegralMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
        if not matrix or not matrix[0]:
            return [[]]
            
        num_rows, num_cols = len(matrix), len(matrix[0])
        # Creiamo una matrice con una riga e una colonna extra di zeri per gestire i bordi
        integral_matrix = [[0] * (num_cols + 1) for _ in range(num_rows + 1)]
        
        for i in range(1, num_rows + 1):
            for j in range(1, num_cols + 1):
                # Logica dell'Inclusion-Exclusion per il pre-calcolo:
                # Valore sopra + Valore a sinistra - Diagonale sopra (contata due volte) + Valore corrente
                integral_matrix[i][j] = (integral_matrix[i-1][j] + 
                                         integral_matrix[i][j-1] - 
                                         integral_matrix[i-1][j-1] + 
                                         matrix[i-1][j-1])
        return integral_matrix

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # Portiamo gli indici alla scala della matrice 1-indexed (quella pre-calcolata)
        r1, c1, r2, c2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1
        
        # Formula per estrarre la somma del rettangolo:
        # Area Totale (fino a r2,c2) - Area sopra - Area a sinistra + Area diagonale (sottratta due volte)
        computed_value = (self.integral_matrix[r2][c2] - 
                          self.integral_matrix[r1 - 1][c2] - 
                          self.integral_matrix[r2][c1 - 1] + 
                          self.integral_matrix[r1 - 1][c1 - 1])
        
        return computed_value
class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        if len(original)!=n*m:
            return []
        matrix=[]
        for i in range(m):
            row=[]
            for j in range(n):
                a=(i*n)+j
                row.append(original[a])
            matrix.append(row)
        return matrix

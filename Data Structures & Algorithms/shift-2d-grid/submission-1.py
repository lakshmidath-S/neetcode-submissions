class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        n=len(grid)
        m=len(grid[0])
        k%=(n*m)
        for _ in range(k):
            temp=[[0]*m for _ in range(n)]
            for i in range(n):
                for j in range(m):
                    if j==m-1:
                        temp[(i+1)%n][0]=grid[i][j]
                    else:
                        temp[i][j+1]=grid[i][j]
            grid=temp
        return grid
            
class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        n=len(grid)
        m=len(grid[0])
        total=n*m
        k%=total
        result=[[0]*m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                old_pos=i*m+j
                new_pos=(old_pos+k)%total
                ni=new_pos//m
                nj=new_pos%m
                result[ni][nj]=grid[i][j]
        return result   

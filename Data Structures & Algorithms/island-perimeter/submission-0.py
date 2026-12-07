class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        i=0
        n=len(grid)
        m=len(grid[0])
        j=0
        perimeter=0
        visited=set()
        def dfs(i,j):
            nonlocal perimeter
            visited.add((i,j))
            dir=[(-1,0),(1,0),(0,1),(0,-1)]
            for di,dj in dir:
                ni=i+di
                nj=j+dj
                if not (0<=ni<n and  0<=nj<m ):
                    perimeter+=1
                elif grid[ni][nj]==0:
                    perimeter+=1
                elif (ni,nj) not in visited:
                    dfs(ni,nj)

        for i in range(n):
            for j in range(m):
                if grid[i][j]:
                    dfs(i,j)
                    return perimeter
        
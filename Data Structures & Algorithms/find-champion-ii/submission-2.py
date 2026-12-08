class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        indigree=[0]*n 
        for i,j in edges:
            indigree[j]+=1
        champion=[]
        for i in range(n):
            if indigree[i]==0:
                champion.append(i)
        return champion[0] if len(champion)==1 else  -1 
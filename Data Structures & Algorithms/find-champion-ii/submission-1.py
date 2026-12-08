class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        fail=set()
        for i,j in edges:
            fail.add(j)
        champion=[i for i in range(n) if i not in fail]
        return champion[0] if len(champion)==1 else -1

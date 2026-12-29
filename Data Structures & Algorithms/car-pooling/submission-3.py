import heapq
class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        heap=[]
        curr=0
        trips.sort(key=lambda x:x[1])
        for pas,start,end in trips:
            while heap and heap[0][0]<=start:
                a,b=heapq.heappop(heap)
                curr-=b
            curr+=pas
            if curr>capacity:
                return False
            heapq.heappush(heap,(end,pas))
        return True
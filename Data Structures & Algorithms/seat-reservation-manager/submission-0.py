import heapq
class SeatManager:
    def __init__(self, n: int):
        self.heap=[]
        for i in range(n):
            heapq.heappush(self.heap,i+1)
    def reserve(self) -> int:
        return heapq.heappop(self.heap)
    def unreserve(self, seatNumber: int) -> None:
        heapq.heappush(self.heap,seatNumber)

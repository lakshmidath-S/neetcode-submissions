class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        time=0
        for i,j,k in trips:
            time=max(time,k)
        arr=[0]*(time+1)
        for pas,start,end in trips:
            arr[start]+=pas
            arr[end]-=pas
        curr=0
        for i in range(time+1):
            curr+=arr[i]
            if curr>capacity:
                return False
        return True
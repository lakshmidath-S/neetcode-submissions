import heapq
from  collections import Counter
class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        freq=Counter(arr)
        count=len(freq)
        bucket=[0]*(len(arr)+1)
        for f in freq.values():
            bucket[f]+=1
        for f in range(1,len(arr)+1):
            if k>=f:
                removed=min(bucket[f],k//f)
                count-=removed
                k-=removed*f
            else:
                break
        return count
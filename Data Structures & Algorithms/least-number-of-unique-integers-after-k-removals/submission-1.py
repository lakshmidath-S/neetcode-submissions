import heapq
from  collections import Counter
class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        a=sorted(Counter(arr).items(),key=lambda x:x[1])
        count=len(a)
        for key,freq in a:
            if k>=freq:
                k-=freq
                count-=1
            else:
                break
        return count

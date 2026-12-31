import heapq
class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        pairs=[]
        for i in range(len(nums1)):
            pairs.append((nums2[i],nums1[i]))
        pairs.sort(reverse=True)
        heap=[]
        curr_sum=0
        greatest=0
        for n1,n2 in pairs:
            heapq.heappush(heap,n2)
            curr_sum+=n2
            if len(heap)>k:
                curr_sum-=heapq.heappop(heap)
            if len(heap)==k:
                greatest=max(greatest,curr_sum*n1)
        
        return greatest

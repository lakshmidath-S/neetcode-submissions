from collections import Counter
class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        counter=Counter(nums)
        points=[0]*(max(nums)+1)
        for num,freq in counter.items():
            points[num]=num*freq
        prev1=0
        prev2=0
        for i in range(len(points)):
            curr=max(prev1,prev2+points[i])
            prev2=prev1
            prev1=curr
        return curr

        

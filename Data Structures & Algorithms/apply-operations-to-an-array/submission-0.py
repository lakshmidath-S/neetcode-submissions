class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        items=[]
        zeros=[]
        i=0
        while i<len(nums):
            if i==len(nums)-1:
                items.append(nums[i])
                break
            if nums[i]==0:
                zeros.append(0)
                i+=1
                continue
            if nums[i]==nums[i+1]:
                items.append(nums[i]*2)
                zeros.append(0)
                i+=2
            else:
                items.append(nums[i])
                i+=1
        return items+zeros
class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        arr={}
        for i in nums:
            if i in arr:
                del arr[i]
            else:
                arr[i]=1
        return [i for i,j in  arr.items()]
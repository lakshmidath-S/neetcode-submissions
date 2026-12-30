class Solution:
    def minMoves2(self, nums: List[int]) -> int:
        count=0
        nums.sort()
        if len(nums)%2==1:
            target=nums[len(nums)//2]
        else:
            target=(nums[len(nums)//2]+nums[len(nums)//2-1])//2
        for i in nums:
            count+=abs(target-i)
        return count

class Solution:
    def minMoves2(self, nums: List[int]) -> int:
        count=0
        nums.sort()
        target=nums[len(nums)//2]
        for i in nums:
            count+=abs(target-i)
        return count

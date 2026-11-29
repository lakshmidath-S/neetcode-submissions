class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        xor=0
        a=0
        b=0
        for i in nums:
            xor^=i
        bit=xor &-xor
        for i in nums:
            if i & bit:
                a^=i
            else:
                b^=i
        return [a,b]
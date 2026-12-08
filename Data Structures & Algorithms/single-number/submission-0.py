class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        xoresp = 0
        for i in range(0, len(nums)):
            xoresp = xoresp ^ nums[i]
        return xoresp
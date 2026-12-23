class Solution:
    def canJump(self, nums: list[int]) -> bool:
        d = len(nums) -1

        for p in range(d-1,-1,-1):
            if p+nums[p] >= d:
                d = p
        return d == 0        
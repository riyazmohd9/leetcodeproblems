class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        res = set(nums)
        if max(nums) <=0:
            return 1

        for n in range(1,max(nums)):
            if n not in res:
                return n
        return max(nums)+1    
        
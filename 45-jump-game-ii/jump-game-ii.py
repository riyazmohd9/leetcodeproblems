class Solution:
    def jump(self, nums: list[int]) -> int:
        d= len(nums)-1
        a=0
        while d:
            for p in range(d-1,-1,-1):
                if p+nums[p]>=d:
                    c=p
            d=c
            a+=1
        return a
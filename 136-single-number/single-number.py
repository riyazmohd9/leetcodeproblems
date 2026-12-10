class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res ={}
        for i in nums:
           res[i] = res.get(i,0)+1
        for i in list(res.keys()):
            if res[i] == 1:
                return i
            
        


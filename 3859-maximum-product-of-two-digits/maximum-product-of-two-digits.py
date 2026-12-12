class Solution:
    def maxProduct(self, n: int) -> int:
        res = list(str(n))
        res.sort()
        return int(res[-1])*int(res[-2])
        
        
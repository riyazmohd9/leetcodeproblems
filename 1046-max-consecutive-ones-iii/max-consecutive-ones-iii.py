class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l,zero_count,maxi = 0,0,0
        for r in range(len(nums)):
            if nums[r] == 0:
                zero_count += 1
            while zero_count >k:
                if nums[l] == 0:
                    zero_count -= 1
                l+=1
            
            maxi = max(maxi,r-l+1)
        return maxi

        
                

        

        

        
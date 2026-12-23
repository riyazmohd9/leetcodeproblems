class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        freq = {}
        pairs = 0
        for x in nums:    
            if x not in freq:
                freq[x] = 0
            pairs += freq[x]        
            freq[x] += 1    
        return pairs
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        l = 0
        visited = set()
        for r in range(len(nums)):
            if nums[r] in visited and abs(l-r) <=k+1:
                return True
            visited.add(nums[r])
            if r-l>=k:
                visited.remove(nums[l])
                l+=1
        return False
            
        

        
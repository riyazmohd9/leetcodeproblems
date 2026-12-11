class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        axar = set()
        l=0
        res=0

        for r in range(len(s)):
            if s[r] not in axar:
                axar.add(s[r])
            else:
                res = max(len(axar),res)
                while s[r] in axar:
                    axar.remove(s[l])
                    l+=1
                axar.add(s[r])
        res = max(len(axar),res)
        return res
                


        
       
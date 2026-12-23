class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        res = strs[0]
        for i in range(len(strs)):
            j = 0
            while j<min(len(strs[i]),len(res)):
                if strs[i][j] != res[j]:
                    break 
                else: j+=1
            res = res[:j]
        return res

        
        
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        res=[0]*(len(edges)+2)
        for i,j in edges:
            res[i]+=1
            res[j]+=1
        for i in range(1,len(res)+2):
            if res[i]==len(edges):
                return i 
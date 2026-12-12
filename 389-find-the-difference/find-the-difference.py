class Solution(object):
    def findTheDifference(self, s, t):
        for i in t:
            if i not in s or t.count(i) != s.count(i):
                return i
                
             
            


        
        
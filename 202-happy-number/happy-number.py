class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        s=set()
        while n!=1 and n not in s:
            s.add(n)

            su=0
            for i in str(n):
                su+=int(i)**2

            n=su

        return n==1
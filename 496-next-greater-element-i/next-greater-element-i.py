class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        dic = {}
        for i in range(len(nums1)):
            dic[nums1[i]] = i
        res = [-1]*len(nums1)
        stack = []
        for i in  nums2:
            while stack and i>stack[-1]:
                res[dic[stack.pop()]] = i
            if i in nums1: stack.append(i)
        return res
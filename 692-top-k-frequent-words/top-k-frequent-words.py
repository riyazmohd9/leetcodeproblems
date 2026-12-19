class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        freq={}
        heap=[]
        for i in words:
            freq[i]=freq.get(i,0)+1
        for key,values in freq.items():
            heapq.heappush(heap,(-values,key))
        res=[]
        for i in range(k):
            v,key=heapq.heappop(heap)
            res.append(key)
        return res
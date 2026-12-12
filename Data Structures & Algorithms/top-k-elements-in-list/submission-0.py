class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        lst = sorted(freq.items(),key=lambda x:x[1], reverse=True)
        lst1 = []
        for i in range(k):
            lst1.append(lst[i][0])
        return lst1
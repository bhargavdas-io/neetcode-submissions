class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {}
        for i in nums:
            hash[i] = 1 + hash.get(i, 0)
        freq_sort = sorted(hash.keys(), key = lambda x:hash[x], reverse = True)
        result = freq_sort[:k]
        return result
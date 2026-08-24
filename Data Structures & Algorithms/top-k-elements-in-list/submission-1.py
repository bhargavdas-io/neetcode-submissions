class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        for i in nums:
            map[i] = 1 + map.get(i, 0)
        freq_sort = sorted(map.keys(), key = lambda x:map[x], reverse = True)
        result = freq_sort[:k]
        return result
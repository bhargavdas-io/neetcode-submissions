from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for i in strs:
            sorted_key = "".join(sorted(i))
            hashmap[sorted_key].append(i)
        return list(hashmap.values())

        
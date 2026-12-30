from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram_map = defaultdict(list)
        result = []
        for s in strs:
            sorted_s = str(sorted(s))
            anagram_map[sorted_s].append(s)
       
        for value in anagram_map.values():
            result.append(value)
        return result
obj = Solution()
print(obj.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))
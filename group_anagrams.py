class Solution:
    def anagram(self, strs: list[str]) -> list[list[str]]:
        dic = {}
        result = []
        for i in strs:
            sorted_s = str(sorted(i))
            if sorted_s in dic:
                dic[sorted_s].append(i)
            else:
                dic[sorted_s] = [i]
        result = list(dic.values())
        return result
obj = Solution()
print(obj.anagram(["eat","tea","tan","ate","nat","bat"]))
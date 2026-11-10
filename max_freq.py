# 3005. Count Elements With Maximum Frequency
class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        dic = {}
        for i in nums:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] = dic[i]+1
        count = 1
        value_list = list(dic.values())
        max_count = max(value_list)
        count = value_list.count(max_count)
        return count*max_count
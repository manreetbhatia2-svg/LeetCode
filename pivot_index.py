# 724. Find Pivot Index
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            if (sum(nums[:i]) == sum(nums[i+1:])):
                return i
        return -1

# better way
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum=0

        for i,num in enumerate(nums):
            right_sum = total-left_sum-num
            if (right_sum == left_sum):
                return i
            left_sum+=num
        return -1
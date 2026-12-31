class Solution:
    def longest_consecutive_sequence(self, nums: list[int] ) -> int:
        count = 0
        numsSet = set(nums)
        for n in numsSet:
            length=0
            if (n-1) not in numsSet:
                while (n+length) in numsSet:
                    length+=1
            count = max(count,length)
        return count
obj = Solution()
print(obj.longest_consecutive_sequence([100,3,1,5,2,105,4]))
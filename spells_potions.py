'''Leetcode: 2300 Successful Pairs of Spells and Potions'''
class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        pairs = []
        i=0
        while i!=(len(spells)):
            pairs.append(0)
            left=0
            right=len(potions)-1

            while(left<=right):
                mid = int((left+right)/2)
                if(potions[mid]*spells[i] >= success):
                    right=mid-1
                else:
                    left=mid+1
            
            if(potions[mid]*spells[i] >= success):
                pairs[i] = len(potions) -(mid)
            else:
                pairs[i] = len(potions) - (mid+1)
            i+=1
        return pairs

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums) # skips dups 
        res = 0 
        for x in nums: 
            if x-1 not in s: 
                length, start = 0, x
                while start in s:
                    length+=1 
                    start+=1
                res = max(res, length)
        return res

            



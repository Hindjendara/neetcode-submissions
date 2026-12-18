class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build the count dict 
        freq = {}
        for x in nums : 
            freq[x] = freq.get(x,0)+1
        # build the bucket with count range from 0 to len(nums)
        r =len(nums)
        bucket = [[] for i in range (r+1)]
        for x, count in freq.items(): 
            bucket[count].append(x)
        result = []
        for count in range(r, 0, -1): 
            result.extend(bucket[count])
        return result[:k]


        

        
        
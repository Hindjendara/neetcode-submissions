class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        hi= max(piles)
        n = len(piles) # num of piles 
        lo = 1
        res = hi
        while lo<= hi: 
            total = 0 
            k = lo + (hi-lo)//2
            for p in piles:  
                total += (p+k-1)//k
            if total> h: 
                lo=k+1 
            else: 
                res = k 
                hi = k-1
        return res
        
            
            

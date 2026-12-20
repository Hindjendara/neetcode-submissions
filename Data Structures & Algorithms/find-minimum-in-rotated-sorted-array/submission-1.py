class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo = 0
        hi = len(nums) - 1
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1    # min is strictly to the right of mid
            else:
                hi = mid        # mid could be the min, so keep it
        return nums[lo]
            
                


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def bs(lo, hi):
            while lo <= hi:
                mid = lo + (hi - lo) // 2
                if nums[mid] == target:
                    return mid
                if nums[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid - 1
            return -1

        # find cut = index of the smallest element
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        cut = lo

        if nums[cut] <= target <= nums[-1]:
            return bs(cut, len(nums) - 1)
        return bs(0, cut - 1)
        
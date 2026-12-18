class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pl = [1] * n   # pl[i] = product of everything left of i
        pr = [1] * n   # pr[i] = product of everything right of i

        for i in range(1, n):
            pl[i] = pl[i - 1] * nums[i - 1]

        for i in range(n - 2, -1, -1):
            pr[i] = pr[i + 1] * nums[i + 1]

        output = []
        for i in range(n):
            output.append(pl[i] * pr[i])
        return output
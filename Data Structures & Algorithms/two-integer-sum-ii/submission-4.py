class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        j = n-1
        i = 0 
        while j > 0: 
            if numbers[i] + numbers[j]> target: 
                 j = j-1
            elif numbers[i] + numbers[j] <target: 
                i = i+1
            else: 
                return[i+1,j+1]
        return []


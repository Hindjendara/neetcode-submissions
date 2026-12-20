class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights)-1
        area = (len(heights)-1)* min(heights[0], heights[j])
        while i<j:  
            if heights[i]<heights[j]: 
                i+=1
            else: 
                j-=1
            area = max(area,(j - i) * min(heights[i], heights[j]))
        return area

            

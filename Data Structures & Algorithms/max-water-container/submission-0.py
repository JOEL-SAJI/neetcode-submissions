class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i = 0
        j = n - 1 
        maxarea = 0
        while i < j:
            w = j - i
            height = min(heights[i],heights[j])

            area = w * height
           

            if area > maxarea:
                maxarea = area
            
            if heights[i]<heights[j]:
                i = i+1
            else:
                j = j-1
        return maxarea
        
        

        
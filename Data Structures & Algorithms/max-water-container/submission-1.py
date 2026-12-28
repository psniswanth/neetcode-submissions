class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        def area(i,j):
            height = min(heights[i],heights[j])
            width = j - i

            return height * width

        max_area = 0
        
        left = 0 
        right = len(heights)-1

        while left < right:
            max_area = max(max_area,area(left,right))

            if heights[left]<heights[right]:
                left += 1

            elif heights[left]>heights[right]:
                right -= 1

            else:
                left += 1


        return max_area
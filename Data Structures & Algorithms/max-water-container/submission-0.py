class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        E.g.

        In: [1,7,2,5,4,7,3,6]
        Out: 36 

        1,7,2,5,4,7,3,6 len = 8 
                        =
          |       |
          |       |   |
          |   |   |   |
          |   | | |   |
          |   | | | | |
          | | | | | | | 
        | | | | | | | | 
          *           * = 6 x 6 = 36 
                        B => left = 1, right = 7 = (right - left) * min(heights[left], heights[right])
        0. Assuming len(heights) > 2 No checks
        1. start from start, end of array with current max_water  = 0 
        2. select the idx in [left, right] with min heights[ids]
        3. if idx is left move inward +1 else backward -1 
        4. compute current water and compare with current max_water
           if current > max_water --> update the max_water 
        5. this is a loop until left < right and then return max_water
        
        """
        left, right = 0, len(heights) - 1
        max_water = 0 
        while left < right:
            current_water = (right - left) * min(heights[left], heights[right])
            if current_water > max_water:
                max_water = current_water

            if heights[left] < heights[right]:
                left += 1 
            else:
                right -=1
        return max_water

        """
        Dry-run

        2 2 2 2 2 2 2 
        | | | | | | | 
        | | | | | | | 
        ^           ^ => len(heights) = 7  curr = 6 x 2  = 12
        ^         ^

        """
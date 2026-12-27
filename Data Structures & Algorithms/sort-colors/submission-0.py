class Solution:

    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        counting_bucket = [0]*3

        for num in nums:
            counting_bucket[num] += 1
        idx = 0
        for color, frequency in enumerate(counting_bucket):
            for _ in range(frequency):
                nums[idx] = color
                idx += 1
                
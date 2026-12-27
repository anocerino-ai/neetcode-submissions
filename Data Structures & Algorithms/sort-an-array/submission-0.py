class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1 : return nums
        peak = nums[len(nums) // 2]
        left = [ num for num in nums if num < peak]
        right = [ num for num in nums if num > peak]
        middle = [num for num in nums if num == peak]
        return self.sortArray(left) + middle + self.sortArray(right)
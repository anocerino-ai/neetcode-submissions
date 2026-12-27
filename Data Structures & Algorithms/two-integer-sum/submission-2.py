
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement_map = {}

        for idx, num in enumerate(nums):
            complement = target - num
            if complement in complement_map:
                return [complement_map[complement],idx]
            complement_map[num] = idx
        
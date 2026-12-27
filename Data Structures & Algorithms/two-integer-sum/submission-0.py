class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement = {}
        for i in range (len(nums)):
            if nums[i] not in complement:
                complement[target - nums[i]] = i
            else:
                return [ complement[nums[i]], i]
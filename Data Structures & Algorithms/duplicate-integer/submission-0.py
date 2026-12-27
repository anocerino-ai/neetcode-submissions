class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        history = set()
        for i in range(len(nums)):
            if nums[i] in history:
                return True
            else:
                history.add(nums[i])

        return False
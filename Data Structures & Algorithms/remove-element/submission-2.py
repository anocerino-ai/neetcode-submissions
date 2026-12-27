class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        n = len(nums)
        idx = 0
        while idx < n:
            if nums[idx] == val:
                n -= 1
                nums[idx], nums[n] = nums[n], nums[idx]
                k += 1
            else:
                idx += 1
        return len(nums) - k
        
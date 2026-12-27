class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = count = 1
        n = len(nums)
        if n <= 1:
            return   n
        nums.sort()
        prev = nums[0]
        for i in range(1, n, 1):
            if nums[i]-prev == 0:
                continue
            if nums[i]-prev == 1  :
                count += 1
            else:
                res = max(res, count)
                count = 1
            prev = nums[i]
        res = max(res, count)
        return res
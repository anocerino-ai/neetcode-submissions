class Solution:
    def twoSumSorted(self, nums, target):
        left_ptr, right_ptr = 0, len(nums) - 1
        res = []
        while left_ptr < right_ptr:
            sum_val = nums[left_ptr] + nums[right_ptr]
            if sum_val == target:
                res.append([nums[left_ptr], nums[right_ptr]])
                # Skip duplicates
                while left_ptr < right_ptr and nums[left_ptr] == nums[left_ptr + 1]:
                    left_ptr += 1
                while left_ptr < right_ptr and nums[right_ptr] == nums[right_ptr - 1]:
                    right_ptr -= 1
                left_ptr += 1
                right_ptr -= 1
            elif sum_val > target:
                right_ptr -= 1
            else:
                left_ptr += 1
        
        return res

    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()  # Sorting the list to use two-pointer technique
        for i in range(len(nums) - 2):  # Ensure that there are at least 3 elements
            if i > 0 and nums[i] == nums[i - 1]:  # Skip duplicates for the first element
                continue
            # Slice the array and call twoSumSorted
            two_sum_result = self.twoSumSorted(nums[i + 1:], -nums[i])
            for two_sum in two_sum_result:
                res.append([nums[i]] + two_sum)
        
        return res

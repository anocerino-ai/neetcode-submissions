class Solution:
    
    def merge(self, left: List[int], right: List[int]) -> List[int]:
        l = r = 0
        sorted_array = []

        while l < len(left) and r < len(right):
            if left[l] < right[r]:
                sorted_array.append(left[l])
                l += 1
            else:
                sorted_array.append(right[r])
                r += 1
        # Append remaining elements, if any
        sorted_array.extend(left[l:])
        sorted_array.extend(right[r:])
        return sorted_array

    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1: return nums

        mid = len(nums) // 2
        left_sorted = self.sortArray(nums[:mid])
        right_sorted = self.sortArray(nums[mid:])

        return self.merge(left_sorted, right_sorted)
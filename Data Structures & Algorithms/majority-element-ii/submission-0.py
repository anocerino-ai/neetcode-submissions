class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        from collections import Counter
        frequency_map = Counter(nums)
        n = len(nums)
        return [val for val, freq in frequency_map.items() if freq > n / 3 ]
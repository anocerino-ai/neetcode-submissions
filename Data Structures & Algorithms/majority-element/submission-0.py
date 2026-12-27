class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import Counter 
        frequency_map = Counter(nums)
        (val, _), = frequency_map.most_common(1)
        return val
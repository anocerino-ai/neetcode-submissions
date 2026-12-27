class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import Counter 
        frequency_map = Counter(nums)
        return frequency_map.most_common(1)[0][0]
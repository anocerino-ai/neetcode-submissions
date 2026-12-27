class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique_values = set(nums) # require O(n)
        longest_seq = 0 
        for num in unique_values: # Require O (len(unique_values))
            if (num-1) not in unique_values:
                curr_seq_len = 1
                while (num + curr_seq_len) in unique_values:
                    curr_seq_len += 1
                longest_seq = max(curr_seq_len, longest_seq)

        return longest_seq
    
    # Time Complexity : O(n)
    # Space Complexity: O(len(uniques_values))
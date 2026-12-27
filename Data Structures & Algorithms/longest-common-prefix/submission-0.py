class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        max_prefix_len = min([len(word) for word in strs])
        start_word = strs[0] 
        for idx in range(max_prefix_len):
            for word in strs:
                if word[idx] != start_word[idx]:
                    return start_word[:idx]
        return start_word[ : max_prefix_len]
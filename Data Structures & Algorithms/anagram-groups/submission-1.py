class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_anagrams = defaultdict(list)
        for word in strs:
            group_anagrams[tuple(sorted(word))].append(word)
        
        return list(group_anagrams.values())
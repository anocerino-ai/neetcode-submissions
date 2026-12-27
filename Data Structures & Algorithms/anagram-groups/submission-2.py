class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)
        for word in strs:
            sign = "".join(sorted(word))
            anagram_map[sign].append(word)

        return [value for value in anagram_map.values()]
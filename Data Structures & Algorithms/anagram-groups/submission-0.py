class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupped_anagrams = defaultdict(list)
        for word in strs:
            sign = ''.join(sorted(word))
            groupped_anagrams[sign].append(word)
            
        return [elem for _ , elem in groupped_anagrams.items()]
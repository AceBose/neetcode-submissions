class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = collections.defaultdict(list)
        for string in strs:
            key = "".join(sorted(string))
            anagram_dict[key].append(string)
        res = []
        for k, val in anagram_dict.items():
            res.append(val)

        return res
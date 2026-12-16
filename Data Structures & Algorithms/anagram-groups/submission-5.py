class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for word in strs:
            s_word = "".join(sorted(word))
            res[s_word].append(word)
        return list(res.values())
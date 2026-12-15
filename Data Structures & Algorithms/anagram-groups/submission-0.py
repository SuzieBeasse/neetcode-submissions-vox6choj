from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grams = defaultdict(list)

        for s in strs:
            a = ''.join(sorted(s))
            grams[a].append(s)
        ans = []
        for l in grams.values():
            ans.append(l)
        return ans


        
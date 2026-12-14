class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = dict()
        for s in strs:
            key = "".join(sorted(list(s)))
            if key not in seen:
                seen[key] = []
            seen[key].append(s)
        return list(seen.values())
            

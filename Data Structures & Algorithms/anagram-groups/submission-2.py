class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = dict()
        for s in strs:
            t = "".join(sorted(s))

            if t not in mp:
                mp[t] = [s]
            else:
                mp[t].append(s)

        return list(mp.values())
            

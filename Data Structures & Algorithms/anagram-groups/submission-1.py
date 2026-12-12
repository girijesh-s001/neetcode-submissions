class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp:dict[str,list[str]]={}
        for s in strs:
            key = "".join(sorted(s))
            mp.setdefault(key,[]).append(s)
        return list(mp.values())
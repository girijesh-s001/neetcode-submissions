class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in mp:
                mp[key]=[]
            mp[key].append(s)
        return list(mp.values())
        
        '''mp:dict[str,list[str]]={}
        for s in strs:
            key = "".join(sorted(s))
            mp.setdefault(key,[]).append(s)
        return list(mp.values())'''
class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = s.find("#",i)
            length = int(s[i:j])
            start = j+1
            i = start+length
            res.append(s[start : i])
        return res
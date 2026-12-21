class Solution:
    def trap(self, h: List[int]) -> int:
        n = len(h)
        l = 0
        r = n-1
        lmax = rmax = 0
        water = 0
        while l<=r:
            if h[l]<=h[r]:
                curr = h[l]
                lmax = max(lmax,curr)
                water += (lmax-curr)
                l += 1
            else:
                curr = h[r]
                rmax = max(rmax,curr)
                water += (rmax-curr)
                r -= 1
        return water
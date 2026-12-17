class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        nge_mp = [0 for i in range(n)]
        i = n-1
        pge = 0
        while i >= 0:
            nge_mp[i] = pge
            pge = max(height[i], pge)
            i -= 1
        
        pge = 0
        total_trapped = 0
        for i in range(n):
            nge = nge_mp[i]
            h = min(nge, pge)
            if h > height[i]:
                total_trapped += (h - height[i])
            pge = max(height[i], pge)
        return total_trapped
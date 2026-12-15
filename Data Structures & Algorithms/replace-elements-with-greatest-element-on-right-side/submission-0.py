class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_elem = -1
        n = len(arr) - 1
        while n >= 0:
            before = arr[n]
            arr[n] = max_elem
            max_elem = max(max_elem, before)
            n -= 1 
        return arr
class Solution:
    #this function return the index of the element
    def helper (arr, n):
        l, r = 0, len(r) - 1
        while l <= r :
            m = (l + r) // 2
            if array[m] > n:
                r = m - 1
            elif array[m] < n:
                l = m + 1
            else:
                return m    


    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        closest = sorted(arr, key=lambda element: abs(element - x))
        return sorted(closest[:k])
        
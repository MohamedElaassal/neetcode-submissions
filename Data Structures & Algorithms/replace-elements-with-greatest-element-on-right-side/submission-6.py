class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        """
          maxx = 5
          maxx = max(maxx, arr[i])
          arr = [2,4,5,3,1,2]
                 i 

          ans[i] = maxx
          ans = [5 , 5 , 3 ,2,2 ,-1]

        """

        maxx = -1
        ans = [0] * len(arr)
        for i in range(len(arr) - 1, -1 , -1):
            ans[i] = maxx
            maxx = max(maxx, arr[i])


        return ans    



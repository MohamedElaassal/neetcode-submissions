class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        #set = [1,2,3,3]

        """
        seen = {}
        nums = [1,2,3,3]

        1st iteration
        seen = {1}
        ----
        2nd iteration
        seen = {1,2}
        ----
        3rd iteration
        seen = {1,2,3}
        ----
        4th(last) iteration
        seen = {1,2,3}
  """
        for num in nums:
            if num in seen:
                return True
            else: 
                seen.add(num)
        return False          


        
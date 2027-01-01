class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       """
       s = abcd
       t = abc
       """

       hash1 = Counter(s)
       hash2 = Counter(t)

       print(hash1)
       print(hash2)
       if len(t) != len(s):
          return False

       return hash1 == hash2            
      
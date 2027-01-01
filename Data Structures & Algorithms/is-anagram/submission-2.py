class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       """
       s = abcd
       t = abc
       """
       if len(t) != len(s):
          return False

       hash1 = {}
       hash2 = {}

       for i in range(len(t)):
          hash1[s[i]] = hash1.get(s[i],0) + 1
          hash2[t[i]] = hash2.get(t[i],0) + 1

       return hash1 == hash2            
      
class Solution:
    def countBits(self, n: int) -> List[int]:
     """
     n = 4
     la representation binaire de 4 est : 100
     0 : 0
     1 : 1
     10 : 1
     11 : 2
     100 : 1

     resultat : [0,1,1,2,1]

     """ 
     res = []
     i = 0
     for i in range(n + 1):
        counter = 0
        while i:
            i &= (i - 1)
            counter += 1
        print(counter)    
        res.append(counter) 
     return res   
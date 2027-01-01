class Solution:
    def countSeniors(self, details: List[str]) -> int:
        counter = nb = n =  s = 0

        for detail in details :
            for i in range(11,13):
                n = int(detail[i])
                s = nb + n
                nb = n * 10
            if s > 60: counter += 1

        return counter        

        
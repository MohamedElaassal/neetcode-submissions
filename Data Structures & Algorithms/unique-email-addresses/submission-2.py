class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:

        unique = set()

        for e in emails:
            newL = ""
            localname, domainame = e.split("@")
            #treat the localname: 
            for c in localname:
                if c == ".": continue
                newL += c
                if c == "+": break

            #no rules for domainnames:
            unique.add((newL, domainame))

        return len(unique)       
        
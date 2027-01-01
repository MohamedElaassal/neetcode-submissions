class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        freq = Counter(students)

        for s in sandwiches:
            if freq[s] == 0:
                break

            freq[s] -= 1

        return sum(freq.values())
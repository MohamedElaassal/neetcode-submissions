"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        sorted_int = sorted(intervals, key = lambda interval: interval.end)

        for interval1 in range(len(sorted_int)):
            for interval2 in range(interval1 + 1 , len(sorted_int)):

                if sorted_int[interval2].start < sorted_int[interval1].end:
                    return False
        return True              

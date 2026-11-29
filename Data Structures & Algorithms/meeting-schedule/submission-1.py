"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # Exmpectations:
        # - Requirements:
        #   - Array of Interval objects that have:
        #     - start time
        #     - end time
        #     - start time < end time
        #   - Can person add all meetings to their schedule without a conflict?
        #     - (0,8),(8,10) is not considered a conflict at 8
        #   - The intervals may be provided in any order
        # - Constraints:
        #   - 0 <= intervals.length <= 500
        #   - 0 <= intervals[i].start < intervals[i].end <= 1,000,000
        
        # Behavior Observed:
        # - intervals = [(0,15),(5,15),(5,10),(15,20)]
        #   - Make 
        #   - I sort the intervals based on the start times in an ascending order
        #   - e.g. [(0,15),(5,15),(5,10),(15,20)] -> [(0,15),(5,15),(5,10),(15,20)]
        #   - Iterate through each interval in sorted intervals starting at the 2nd one:
        #     - If interval's start time == previous interval's start time:
        #       - return False
        #     - Else:
        #       - If interval's start time < previous interval's end time:
        #         - return False
        #       - Else:
        #         - If interval's end time <= previous interval's end time;
        #           - return False
        #   - Return true

        if len(intervals) <= 1:
            return True

        sortedIntervals = sorted(intervals, key=lambda x: x.start)

        for i in range(1,len(sortedIntervals)):
            previousInterval = sortedIntervals[i-1]
            currentInterval = sortedIntervals[i]
            if previousInterval.start == currentInterval.start:
                return False
            else:
                if previousInterval.end > currentInterval.start:
                    return False
                else:
                    if previousInterval.end >= currentInterval.end:
                        return False

        return True
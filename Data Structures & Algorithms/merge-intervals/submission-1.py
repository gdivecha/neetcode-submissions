class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Expectations:
        # - Requirements:
        #   - Given array of intervals where intervals[i] = [starti, endi]
        #   - Merge all overlapping intervals
        #   - Return an array of all non-overlapping intervals that cover all intervals
        #   - Return answer in any order
        #   - Intervals are non-overlapping if they have no common point. 
        #     For example, [1, 2] and [3, 4] are non-overlapping, but [1, 2] 
        #     and [2, 3] are overlapping.
        # - Constraints:
        #   - 1 <= intervals.length <= 1000
        #   - intervals[i].length == 2
        #   - 0 <= start <= end <= 1000

        # Pseudocode:
        # - Create a dict or hashmap called distinctIntervalMap that holds:
        #   - Key = A start number in an interval
        #   - Value = The highest end number that start number has in any interval
        #             that starts with that start number
        # - Iterate through intervals and for each interval:
        #   - If interval[0] doesnt exist as a key in distinctIntervalMap:
        #     - distinctIntervalMap[interval[0]] = interval[1]
        #   - Else:
        #     - If distinctIntervalMap.get(interval[0]) < interval[1]:
        #       - distinctIntervalMap[interval[0]] = interval[1]
        # - e.g. [[1,3],[1,5],[5,5],[5,6][6,7]] -> {1:5,5:6,6:7}
        # - Create an array called distinctIntervals = []
        # - Iterate through all key value pairs in distinctIntervalMap:
        #   - distinctIntervals.append([key,value])
        # - sortedDistinctntervals = sorted(distinctIntervals, key = lambda x: x[0])
        #   - This gives us all distinct intervals sorted by start times:
        # - e.g. {1:5,5:6,6:7} -> [[1,5],[5,6],[6,7]]
        # - What we did in Meeting rooms
        # - uniqueIntervals = [first interval] -> [[1,5]]
        # - Iterate through sortedDistinctntervals from 2nd element to last
        #   and for each sortedDistinctnterval in there:
        #   - Get the top interval in uniqueIntervals and call it prevInterval:
        #   - If prevInterval[1] >= sortedDistinctnterval[0]:
        #     - Change the top interval in uniqueIntervals to [...,sortedDistinctnterval[1]]
        #   - Else:
        #     - uniqueIntervals.append(sortedDistinctnterval)
        # - Return uniqueIntervals

        distinctIntervalMap = {}
        for interval in intervals:
            if interval[0] not in distinctIntervalMap:
                distinctIntervalMap[interval[0]] = interval[1]
            elif distinctIntervalMap[interval[0]] < interval[1]:
                distinctIntervalMap[interval[0]] = interval[1]

        distinctIntervals = []
        for lowerBound,upperBound in distinctIntervalMap.items():
            distinctIntervals.append([lowerBound,upperBound])

        sortedDistinctIntervals = sorted(distinctIntervals, key = lambda x: x[0])

        uniqueDistinctIntervals = [sortedDistinctIntervals[0]]

        for i in range(1,len(sortedDistinctIntervals)):
            prevInterval = uniqueDistinctIntervals[-1]
            currentInterval = sortedDistinctIntervals[i]
            if prevInterval[1] >= currentInterval[0]:
                if prevInterval[1] < currentInterval[1]:
                    uniqueDistinctIntervals[-1][1] = currentInterval[1]
            else:
                uniqueDistinctIntervals.append(currentInterval)

        return uniqueDistinctIntervals
        

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        N = len(intervals)

        res = []
        i = 0
        # Just add all the intervals before that don't overalp
        while i < N and intervals[i][1] < newInterval[0]: 
            res.append(intervals[i])
            i += 1
        # Merge all the intervals that do overlap
        while i < N and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(intervals[i][0], newInterval[0])
            newInterval[1] = max(intervals[i][1], newInterval[1])
            i += 1
        # Append the new merged interval
        res.append(newInterval)
        # Add the remaining elements that start after the newInterval
        while i < N:
            res.append(intervals[i])
            i += 1
        return res
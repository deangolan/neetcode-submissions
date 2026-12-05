class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        start, end = intervals[0]
        for s, e in intervals[1:]:
            if s <= end:
                end = max(e, end)
            else:
                res.append([start, end])
                start = s
                end = e
        res.append([start, end])
        return res
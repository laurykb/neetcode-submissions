class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        def borne_droite(intervals):
            return intervals[1]
        
        intervals.sort(key = borne_droite)

        removed = 0
        prev_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start < prev_end:
                removed +=1
            else:
                prev_end = end
        return removed        
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        def borne_gauche(intervals):
            return intervals[0]
        
        intervals.sort(key = borne_gauche)
        res = []
        courant = intervals[0][:]

        for intervalle in intervals[1:]:
            if intervalle[0] <= courant[1]:
                courant[1] = max(intervalle[1], courant[1])
            else:
                res.append(courant)
                courant = intervalle[:]

        res.append(courant)
        return res
        
        
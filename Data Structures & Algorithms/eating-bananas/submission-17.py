class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l, r = 1, max(piles)

        while l < r:
            mid = (l + r) // 2
            hours_spent = 0

            for p in piles:
                hours_spent += math.ceil(p / mid)
            
            if hours_spent <= h:
                r = mid
            
            if hours_spent > h:
                l = mid + 1
        return r
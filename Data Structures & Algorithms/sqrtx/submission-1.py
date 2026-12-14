class Solution:
    def mySqrt(self, x: int) -> int:

        if x < 2:
            return x
        
        l, r = 2, x // 2

        while l <= r:
            pivot = (l +r) //2
            num = pivot * pivot

            if num > x:
                r = pivot - 1
            
            else:
                l = pivot + 1
        return r
        
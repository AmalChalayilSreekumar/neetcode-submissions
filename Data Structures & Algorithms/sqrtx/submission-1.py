class Solution:
    def mySqrt(self, x: int) -> int:

        if x == 0:
            return 0

        if x == 1:
            return 1
        
        left,right = 0,x

        tot = 0

        seen = set()

        while left<right:

            mid = (right+left)//2

            if mid in seen:
                return mid
            seen.add(mid)
            

            tot = mid*mid

            if tot>x:
                right = mid
            elif tot<x:
                left = mid
            else:
                return mid
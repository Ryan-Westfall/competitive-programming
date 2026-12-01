class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a,b)
        ac = math.lcm(a,c)
        bc = math.lcm(b,c)
        abc = math.lcm(a,b,c)
        
        # *****XXXXX
        def predicate(x):
            aValid = int(x // a)
            bValid = int(x // b)
            cValid = int(x // c)

            abValid = int(x // ab)
            acValid = int(x // ac)
            bcValid = int(x // bc)

            abcValid = int(x // abc)

            totalValids = (aValid + bValid + cValid) - (abValid + acValid + bcValid) + abcValid
            return totalValids >= n 

        left = 0
        right = n * min(a, b, c)

        while left < right:
            mid = (left + right) // 2
            if predicate(mid):
                right = mid
            else:
                left = mid + 1


        return left




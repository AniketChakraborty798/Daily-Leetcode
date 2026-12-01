from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return x // gcd(x, y) * y

        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = (mid // a + mid // b + mid // c
                   - mid // ab - mid // bc - mid // ac
                   + mid // abc)
            if cnt >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
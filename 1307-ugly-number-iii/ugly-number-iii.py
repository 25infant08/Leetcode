class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        from math import gcd
        ab=a*b//gcd(a,b)
        bc=b*c//gcd(b,c)
        ac=a*c//gcd(a,c)
        abc=ab*c//gcd(ab,c)
        l,r=1,2*10**9
        while l<r:
            m=(l+r)//2
            count=m//a+m//b+m//c-m//ab-m//bc-m//ac+m//abc
            if count>=n:
                r=m
            else:
                l=m+1
        return l
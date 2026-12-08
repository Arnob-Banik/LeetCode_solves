class Solution:
    def reverse(self, x: int) -> int:
        value=0
        sign=1
        if x<0:
            sign=-1
        
        limit = 2**31-1 if sign==1 else 2**31
        x = abs(x)
        while True:
            if x==0:
                break
            digit = x%10
            if value > (limit - digit)//10:
                return 0
            value=value*10+digit
            x=x//10
        
        return sign*value
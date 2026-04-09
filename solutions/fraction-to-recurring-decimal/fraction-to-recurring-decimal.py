class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator ==0:
            return "0"
        sign="-" if (numerator<0) ^ (denominator<0) else ""
        num,dec=abs(numerator),abs(denominator)
        intr=str(num//dec)
        rem=num%dec
        if rem==0:
            return sign+intr
        res=sign+intr+"."
        remmp={}
        while rem!=0:
            if rem in remmp:
                idx=remmp[rem]
                res=res[:idx]+"("+res[idx:]+")"
                return res  
            remmp[rem] = len(res)
            rem*=10
            res+=str(rem//dec)
            rem%=dec
        return res  
        
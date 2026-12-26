class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l,h= 0,num
        while(l<=h):
            m= l+((h-l)//2)
            if m*m<num:
                l=m+1
            elif m*m>num:
                h=m-1
            else:
                return True
        return False
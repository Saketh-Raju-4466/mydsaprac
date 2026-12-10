class Solution:
    def isPowerOfThree(self, n: int) -> bool:
         #by loops 
       # while n%2==0:
            #n//=2
            
        #return n==1 
        #by recursion 
        if n<= 0 :
            return False
        if n==1 :
            return True
        if n%3!=0:
            return False 
        #recursive case 
        return self.isPowerOfThree(n//3)
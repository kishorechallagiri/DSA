class Solution(object):
    def validDigit(self, n, x):
        n = str(n)
        if int(n[0]) == x:
            return False
        count = 0    
        for i in range(len(n)):
            if int(n[i]) == x:
                count += 1
        if count:
            return True 
        return False           
            

            

        
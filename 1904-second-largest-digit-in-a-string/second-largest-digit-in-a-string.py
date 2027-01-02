class Solution(object):
    def secondHighest(self, s):
        second=-1
        first=-1      
        for ch in s:
            if ch.isdigit():
                num=int(ch)
                if num>first:
                    second=first
                    first=num
                elif num > second and num != first:
                    second = num
        return second    
        
    
                


       
        
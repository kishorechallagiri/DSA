class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        maxval =  max(candies)
        x = 0
        for i in range(len(candies)):
            sumval = candies[i] + extraCandies
            if sumval >= maxval:
                candies[x] = True
                x += 1
                sumval = 0
            else:
                candies[x] = False
                x += 1
                sumval = 0

        return candies    

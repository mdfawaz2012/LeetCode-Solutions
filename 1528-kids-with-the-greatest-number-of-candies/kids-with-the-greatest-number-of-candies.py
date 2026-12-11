
class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        result = []
        
        maxCandies = max(candies)

        for i in range(len(candies)):
            if candies[i] + extraCandies >= maxCandies:
                result.append(True)
            else:
                result.append(False)

        return result
 
class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """

        maior = 0
        boolean = []

        for quant in candies:
            if quant > maior:
                maior = quant
        
        for quant in candies:
            if(quant + extraCandies >= maior):
                boolean.append(True)
            else:
                boolean.append(False)
        
        return boolean

        
class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """

        contador = 0

        for i in range(len(flowerbed)):
            if(i == 0):
                if(flowerbed[i] == 0 and i + 1 < len(flowerbed) and flowerbed[i + 1] == 0):
                    flowerbed[i] = 1
                    contador += 1
            elif(flowerbed[i] == 0 and i + 1 < len(flowerbed) and flowerbed[i + 1] == 0 and flowerbed[i - 1] == 0):
                flowerbed[i] = 1
                contador += 1
            elif(flowerbed[i] == 0 and i == len(flowerbed) - 1 and flowerbed[i - 1] == 0):
                flowerbed[i] = 1
                contador += 1

        if len(flowerbed) == 1:
            if flowerbed[0] == 0:
                contador = 1
            else:
                contador == 0


        return n <= contador





        
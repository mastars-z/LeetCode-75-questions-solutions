class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if not flowerbed:
            return False
        if len(flowerbed) == 1 and n == 1:
            if flowerbed[0] == 0:
                return True
            else:
                return False
        first = 0
        while first < len(flowerbed) and n > 0:
            if flowerbed[first] == 0:
                if first == 0 and flowerbed[first + 1] == 0:
                    flowerbed[first] = 1
                    n -= 1
                elif first == len(flowerbed) - 1 and flowerbed[first - 1] == 0:
                    flowerbed[first] = 1
                    n -= 1
                elif first != 0 and first != len(flowerbed) - 1 and flowerbed[first + 1] == 0 and flowerbed[first - 1] == 0:
                    flowerbed[first] = 1
                    n -= 1
            first += 1
        if n == 0:
            return True
        print (flowerbed, n)
        return False
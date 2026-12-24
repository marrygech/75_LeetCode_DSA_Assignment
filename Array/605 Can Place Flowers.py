class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
       flowerbed = [0] + flowerbed + [0]
       counter = 0
       i = 0
       while i < len(flowerbed) -2:
          if flowerbed[i] == 0 and flowerbed[i+1] == 0 and flowerbed[i+2] == 0:
            counter += 1
            i += 2
          else:
            i += 1
       return n <= counter

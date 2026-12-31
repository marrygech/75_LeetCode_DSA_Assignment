class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        height = 0
        max_height = 0
        for step in gain:
            height += step
            if height > max_height:
                max_height = height
        return max_height   

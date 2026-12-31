class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        start = 0
        zeros = 0
        long = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeros += 1
            while zeros > k:
                if nums[start] == 0:
                    zeros -= 1
                start += 1
            long = max(long, right - start + 1)
        return long      

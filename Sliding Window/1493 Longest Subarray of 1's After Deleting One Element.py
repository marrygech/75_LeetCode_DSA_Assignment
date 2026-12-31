class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        start = 0
        zeros = 0
        long = 0
        for end in range(len(nums)):
            if nums[end] == 0:
                zeros += 1
            while zeros > 1:
                if nums[start] == 0:
                    zeros -= 1
                start += 1
            long = max(long, end - start)
        return long       

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """ 
        first = 0
        second = 1
        while second < len(nums):
            if nums[first] == 0:
                if nums[second] != 0:
                    nums[first], nums[second] = nums[second], nums[first]
                    first += 1
                    second += 1
                else:
                    second += 1
            else:
                  first += 1
                  second += 1
        return nums          

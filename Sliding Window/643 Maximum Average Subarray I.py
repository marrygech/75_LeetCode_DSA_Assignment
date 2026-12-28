class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left = 0
        sums = sum(nums[:k])
        max = sums/k
        for right in range(len(nums) -k):
            sums -= nums[left]
            sums += nums[right+k]
            avg = sums /k
            if avg > max:
                max = avg
            left += 1
        return max        

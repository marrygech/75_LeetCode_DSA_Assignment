class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        v = set("aeiou")
        count = high = sum(c in v for c in s[:k])
        for i in range(k, len(s)):
            count += (s[i] in v) - (s[i - k] in v)
            if count > high:
                high = count
        return high       

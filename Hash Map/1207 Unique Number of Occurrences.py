class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = Counter(arr)
        freqs = counts.values()
        return len(freqs) == len(set(freqs))

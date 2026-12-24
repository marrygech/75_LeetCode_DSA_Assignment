class Solution:
    def reverseWords(self, s: str) -> str:
     s = s.strip().split()
     clean = []
     i = len(s) -1
     while i >= 0:
         clean.append(s[i].strip())
         i -= 1
     return " ".join(clean)        

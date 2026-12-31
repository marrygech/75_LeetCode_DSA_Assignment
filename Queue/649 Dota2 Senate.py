class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        r = deque(i for i, c in enumerate(senate) if c == "R")
        d = deque(i for i, c in enumerate(senate) if c == "D")
        while r and d:
            ri, di = r.popleft(), d.popleft()
            if ri < di:
                r.append(ri + n)
            else:
                d.append(di + n)
        return "Radiant" if r else "Dire"       

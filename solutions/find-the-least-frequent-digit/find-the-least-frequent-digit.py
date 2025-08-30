class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        from collections import Counter
        cntd=Counter(str(n))
        freq=min(cntd.values())
        ls=[]
        for i, cnt in cntd.items():
            if cnt==freq:
                ls.append(int(i))
        return min(ls)
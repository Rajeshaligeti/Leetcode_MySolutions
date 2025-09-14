class Solution:
    def isValid(self, s: str) -> bool:
        hm = {")": "(", "}": "{", "]": "["}
        a = []
        for i in s:
            if i in hm.values():
                a.append(i)
            elif i in hm:
                if not a or a[-1] != hm[i]:
                    return False
                a.pop()
        return not a

            


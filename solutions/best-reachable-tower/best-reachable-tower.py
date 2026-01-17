class Solution:
    def bestTower(self, towers: List[List[int]], center: List[int], radius: int) -> List[int]:
        cx,cy=center
        best=-1
        bestx=besty=-1
        for x,y,q in towers:
            d=abs(x-cx)+abs(y-cy)
            if d<=radius:
                if q>best or(q==best and (x<bestx or(x==bestx and y<besty))):
                    best,bestx,besty=q,x,y
        return [bestx,besty] if best!=-1 else [-1,-1]
        
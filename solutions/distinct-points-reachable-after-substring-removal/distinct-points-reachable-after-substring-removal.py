class Solution:
    def distinctPoints(self, s: str, k: int) -> int:
        cnt=s
        n=len(s)
        pre=[(0,0)]*(n+1)
        for i in range(n):
            x,y=pre[i]
            if s[i]=='U':y+=1
            elif s[i]=='D':y-=1
            elif s[i]=='L':x-=1
            elif s[i]=='R':x+=1
            pre[i+1]=(x,y)
        seen=set()
        for i in range(n-k+1):
            st=pre[i]
            end=pre[n]
            rm=pre[i+k]
            fx=end[0]-(rm[0]-st[0])
            fy=end[1]-(rm[1]-st[1])
            seen.add((fx,fy))
        return len(seen)
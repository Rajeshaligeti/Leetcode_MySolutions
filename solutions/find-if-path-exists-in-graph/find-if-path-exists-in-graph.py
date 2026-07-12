class Solution:
    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:
        p=list(range(n))
        def find(x):
            if p[x]!=x:
                p[x]=find(p[x])
            return p[x]
        for i,j in edges:
            p[find(i)]=find(j)
        return find(source)==find(destination)
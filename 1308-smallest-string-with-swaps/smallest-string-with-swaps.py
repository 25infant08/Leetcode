class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent=list(range(len(s)))
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        for a,b in pairs:
            pa,pb=find(a),find(b)
            if pa!=pb:
                parent[pa]=pb
        groups={}
        for i in range(len(s)):
            p=find(i)
            groups.setdefault(p,[]).append(s[i])
        for v in groups.values():
            v.sort(reverse=True)
        res=[]
        for i in range(len(s)):
            res.append(groups[find(i)].pop())
        return ''.join(res)
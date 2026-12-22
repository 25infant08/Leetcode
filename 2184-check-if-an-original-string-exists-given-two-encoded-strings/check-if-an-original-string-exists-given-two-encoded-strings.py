from functools import lru_cache
class Solution:
    def possiblyEquals(self,s1:str,s2:str)->bool:
        n,m=len(s1),len(s2)
        @lru_cache(None)
        def dfs(i,j,d):
            if i==n and j==m:
                return d==0
            if i<n and s1[i].isdigit():
                x=0
                for k in range(i,min(i+3,n)):
                    if not s1[k].isdigit():
                        break
                    x=x*10+int(s1[k])
                    if dfs(k+1,j,d+x):
                        return True
            if j<m and s2[j].isdigit():
                x=0
                for k in range(j,min(j+3,m)):
                    if not s2[k].isdigit():
                        break
                    x=x*10+int(s2[k])
                    if dfs(i,k+1,d-x):
                        return True
            if d>0 and j<m and s2[j].isalpha():
                if dfs(i,j+1,d-1):
                    return True
            if d<0 and i<n and s1[i].isalpha():
                if dfs(i+1,j,d+1):
                    return True
            if d==0 and i<n and j<m and s1[i]==s2[j] and s1[i].isalpha():
                if dfs(i+1,j+1,0):
                    return True
            return False
        return dfs(0,0,0)
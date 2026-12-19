class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        

        def dfs(i, j):
            if j == len(p):
                return i == len(s)

            isMatch = i < len(s) and  (s[i] == p[j] or p[j] == ".")

            if j + 1 < len(p) and p[j + 1] == "*":
                return (isMatch and dfs(i + 1, j)) or (dfs(i, j + 2))

            if isMatch and dfs(i + 1, j + 1):
                return True
            
            return False

        return dfs(0, 0)
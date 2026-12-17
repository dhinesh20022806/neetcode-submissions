class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        adj = {}

        for word in words:
            for c in word:
                adj[c] = []
        
        for i in range(len(words) - 1):

            wordone = words[i]
            wordtwo = words[i + 1]

            wordoneLen = len(wordone)
            wordtwoLen = len(wordtwo)

            minLen = min(wordoneLen, wordtwoLen)

            if wordtwoLen < wordoneLen and wordone[:minLen] == wordtwo[:minLen]:
                return ""
            
            for j in range(minLen):                
                if wordone[j] != wordtwo[j]:
                    adj[wordone[j]].append(wordtwo[j])
                    break
        res = []
        visited = {}

        def dfs(c):

            if c in visited:
                return visited[c]
            
            visited[c] = True

            for i in adj[c]:
                if dfs(i):
                    return True

            visited[c] = False
            res.append(c)

        for c in adj:
            if dfs(c):
                return ""
        
        res.reverse()
        return "".join(res)
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        adj = {}
        for i in range(1, n + 1):
            adj[i] = []
        
        for src, dst, wei in times:
            adj[src].append((dst, wei))
        
        minmumDelay = [(0, k)]
        heapq.heapify(minmumDelay)
        visited = set()
        res = 0
    
        while minmumDelay:
            w1, n1 = heapq.heappop(minmumDelay)

            if n1 in visited:
                continue
            res = max(w1, res)
            visited.add(n1)
            for n2, w2 in adj[n1]:
                heapq.heappush(minmumDelay, (w1 + w2, n2))
        return res if len(visited) == n else -1
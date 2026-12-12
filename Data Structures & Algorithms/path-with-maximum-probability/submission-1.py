class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        

        adj = {}

        for i in range(n):
            adj[i] = []
        for i in range(len(edges)):
            src, dst = edges[i]
            adj[src].append((succProb[i], dst))
            adj[dst].append((succProb[i], src))
        maxHeap = [(-1, start_node)]
        visited = set()
        while maxHeap:
            w1, n1 = heapq.heappop(maxHeap)
            if n1 in visited:
                continue
            if end_node == n1:
                return -w1
            visited.add(n1)
            for w2,n2 in adj[n1]:
                heapq.heappush(maxHeap, (w2 * w1, n2))
        return 0

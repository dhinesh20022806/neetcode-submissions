"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if node is None:
            return None 
        
        oldToNew = {}

        q = deque([node])

        copy = Node(node.val)
        
        oldToNew[node] = copy

        while q:

            curr = q.popleft()

            for nei in curr.neighbors:

                if not nei in oldToNew:
                    q.append(nei)
                    oldToNew[nei] = Node(nei.val)
                oldToNew[curr].neighbors.append(oldToNew[nei])
        return oldToNew[node] if node else None








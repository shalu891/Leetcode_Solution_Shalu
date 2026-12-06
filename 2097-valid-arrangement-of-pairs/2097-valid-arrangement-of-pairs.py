from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        adj = defaultdict(list)
        in_deg = defaultdict(int)
        out_deg = defaultdict(int)
        
        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1
            
        start = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start = node
                break
                
        stack = [start]
        path = []
        
        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        path.reverse()
        
        res = []
        for i in range(len(path) - 1):
            res.append([path[i], path[i + 1]])
            
        return res
        
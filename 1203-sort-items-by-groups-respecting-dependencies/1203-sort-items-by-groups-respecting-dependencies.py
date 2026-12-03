from collections import deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        g_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = g_id
                g_id += 1

        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_graph = [[] for _ in range(g_id)]
        group_indeg = [0] * g_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indeg[curr] += 1
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indeg[group[curr]] += 1

        def topo_sort(graph, indeg):
            q = deque([i for i in range(len(indeg)) if indeg[i] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == len(indeg) else []

        item_order = topo_sort(item_graph, item_indeg)
        group_order = topo_sort(group_graph, group_indeg)

        if not item_order or not group_order:
            return []

        grouped_items = [[] for _ in range(g_id)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        res = []
        for g in group_order:
            res.extend(grouped_items[g])

        return res
class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))

        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        for a, b in pairs:
            union(a, b)

        groups = {}
        for i in range(n):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(i)

        res = list(s)
        for indices in groups.values():
            chars = sorted(res[i] for i in indices)
            for idx, char in zip(indices, chars):
                res[idx] = char

        return "".join(res)
        
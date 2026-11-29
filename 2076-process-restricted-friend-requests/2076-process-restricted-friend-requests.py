class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        res = []
        for u, v in requests:
            pu, pv = find(u), find(v)
            if pu == pv:
                res.append(True)
                continue

            valid = True
            for x, y in restrictions:
                px, py = find(x), find(y)
                if (pu == px and pv == py) or (pu == py and pv == px):
                    valid = False
                    break

            if valid:
                parent[pu] = pv
            res.append(valid)

        return res 

        
        
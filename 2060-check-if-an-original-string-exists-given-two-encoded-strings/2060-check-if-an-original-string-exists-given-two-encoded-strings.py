class Solution(object):
    def possiblyEquals(self, s1, s2):
        n1, n2 = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            if (i, j, diff) in memo:
                return memo[(i, j, diff)]

            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit():
                val = 0
                k = i
                while k < n1 and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        memo[(i, j, diff)] = True
                        return True
                    k += 1
                memo[(i, j, diff)] = False
                return False

            if j < n2 and s2[j].isdigit():
                val = 0
                k = j
                while k < n2 and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        memo[(i, j, diff)] = True
                        return True
                    k += 1
                memo[(i, j, diff)] = False
                return False

            if diff > 0:
                if j < n2 and dfs(i, j + 1, diff - 1):
                    memo[(i, j, diff)] = True
                    return True
            elif diff < 0:
                if i < n1 and dfs(i + 1, j, diff + 1):
                    memo[(i, j, diff)] = True
                    return True
            else:
                if i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                    memo[(i, j, diff)] = True
                    return True

            memo[(i, j, diff)] = False
            return False

        return dfs(0, 0, 0)
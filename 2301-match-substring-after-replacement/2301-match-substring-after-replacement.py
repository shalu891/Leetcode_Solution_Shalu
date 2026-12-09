from collections import defaultdict

class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        mp = defaultdict(set)
        for old, new in mappings:
            mp[old].add(new)
            
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mp[sub[j]]:
                    match = False
                    break
            if match:
                return True
                
        return False
class Solution(object):
    def appealSum(self, s):
        last_seen = {}
        total = 0
        curr = 0
        
        for i, ch in enumerate(s):
            curr += i - last_seen.get(ch, -1)
            last_seen[ch] = i
            total += curr
            
        return total
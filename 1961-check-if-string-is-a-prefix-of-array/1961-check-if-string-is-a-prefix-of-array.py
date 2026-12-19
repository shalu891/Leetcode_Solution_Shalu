class Solution(object):
    def isPrefixString(self, s, words):
        res = ""
        for w in words:
            res += w
            if res == s:
                return True
            if len(res) > len(s):
                return False
        return False
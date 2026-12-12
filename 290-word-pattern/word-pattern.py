class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False
        a = {}
        b = {}
        for i in range(len(pattern)):
            if pattern[i] in a:
                if a[pattern[i]] != words[i]:
                    return False
            else:
                a[pattern[i]] = words[i]
            if words[i] in b:
                if b[words[i]] != pattern[i]:
                    return False
            else:
                b[words[i]] = pattern[i]
        return True
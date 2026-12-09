class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d = {}
        for x, y in mappings:
            if x not in d:
                d[x] = set()
            d[x].add(y)
        n = len(s)
        m = len(sub)
        for i in range(n - m + 1):
            flag = True
            for j in range(m):
                if s[i+j] == sub[j]:
                    continue
                if sub[j] in d and s[i+j] in d[sub[j]]:
                    continue
                flag = False
                break
            if flag:
                return True
        return False
                
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        freq.sort()
        distinct = sum(f > 0 for f in freq)
        ans = 0
        for f in freq:
            if distinct <= k:
                break
            if f > 0:
                ans += f
                distinct -= 1
        return ans
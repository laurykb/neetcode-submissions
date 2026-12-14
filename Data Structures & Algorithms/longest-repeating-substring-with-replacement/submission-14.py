class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        window = {}
        res, l = 0, 0
        maxFrequency = 0

        for r in range(len(s)):
            window[s[r]] = 1 + window.get(s[r], 0)

            maxFrequency = max(maxFrequency, window[s[r]])

            while (r - l + 1) - maxFrequency > k:
                window[s[l]]-=1
                l+=1
            res = max(res, r - l + 1)
        return res
        

        
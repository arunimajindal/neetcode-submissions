class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        t_freq = {}
        window_freq = {}
        left = 0

        for ch in t:
            t_freq[ch] = t_freq.get(ch,0) + 1

        min_len = float('inf')
        start = 0
        required = len(t_freq)
        formed = 0

        for right in range(len(s)):
            ch = s[right]
            window_freq[ch] = window_freq.get(ch,0)+1

            if ch in t_freq and window_freq[ch] == t_freq[ch]:
                formed += 1

            while formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                old = s[left]
                window_freq[old] -= 1

                if old in t_freq and window_freq[old] < t_freq[old]:
                    formed -= 1

                left += 1
        if min_len == float('inf'):
            return ""

        return s[start: start + min_len]


            

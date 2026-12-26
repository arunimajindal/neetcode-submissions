class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_freq = {}
        window_freq = {}

        for ch in s1:
            s1_freq[ch] = s1_freq.get(ch, 0) + 1
        
        for i in range(len(s1)):
            ch = s2[i]
            window_freq[ch] = window_freq.get(ch, 0) + 1

        if s1_freq == window_freq :
            return True

        left = 0

        for right in range(len(s1), len(s2)):
            ch = s2[right]
            window_freq[ch] = window_freq.get(ch, 0) + 1

            old = s2[left]
            window_freq[old] -= 1

            if window_freq[old] == 0:
                del window_freq[old]

            left += 1
            if s1_freq == window_freq :
                return True

        return False
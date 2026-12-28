class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)==0:
            return 0
        if len(s)==1:
            return 1

        left = 0
        seen = set()

        max_len = 0
        seen.add(s[left])

        for right in range(1,len(s)):
            if (s[right] not in seen):
                seen.add(s[right])
                max_len = max(max_len,right-left+1)
                
            else:
                while (s[right] in seen) and left<right:
                    seen.remove(s[left])
                    left += 1
                seen.add(s[right])
                max_len = max(max_len,right-left+1)

        return max_len
            
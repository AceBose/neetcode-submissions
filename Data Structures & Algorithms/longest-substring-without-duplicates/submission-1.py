class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
            if len(s) == 0:
                return 0
            
            charDict = collections.defaultdict(int)

            left, right = 0,0
            length = 0

            for right in range(len(s)):
                if s[right] in charDict and charDict[s[right]] >= left:
                    left = charDict[s[right]] + 1
                
                charDict[s[right]] = right
                length = max(length, right - left + 1)
                
                right += 1
                
            return length
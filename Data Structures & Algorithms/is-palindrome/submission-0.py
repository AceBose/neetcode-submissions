class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join([c.lower() if c.isalnum() else "" for c in s])
        left, right = 0, len(s)-1
        while (left <= right):
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        
        return True
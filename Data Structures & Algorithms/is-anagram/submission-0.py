class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charDict = defaultdict(int)
        for c in s:
            charDict[c] += 1
        
        for c in t:
            charDict[c] -= 1
        
        for val in charDict.values():
            if val != 0:
                return False
        return True
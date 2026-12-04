class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countDict = collections.defaultdict(int)
        for num in nums:
            countDict[num] += 1
        lists = sorted([(value, key) for key,value in countDict.items()], key=lambda x:x[0], reverse=True)
        return [lists[i][1] for i in range(k)]
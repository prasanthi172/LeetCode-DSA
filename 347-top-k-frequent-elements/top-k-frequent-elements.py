class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        fre=Counter(nums)
        a=fre.most_common(k)
        return [i for i,j in a]
            
        
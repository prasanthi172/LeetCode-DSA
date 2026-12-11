class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n=len(nums)
       
        fre=Counter(nums)
        for i,j in fre.items():
            if j>n//2:
                return i

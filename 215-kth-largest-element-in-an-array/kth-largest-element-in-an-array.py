class Solution(object):
    def findKthLargest(self, nums, k):
        a=sorted((nums))
        return a[-k]
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        
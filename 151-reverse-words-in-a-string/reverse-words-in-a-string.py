class Solution(object):
    def reverseWords(self, s):
        for i in range(len(s)):
            w=s.split()
            w.reverse()
            return ' '.join(w)
        """
        :type s: str
        :rtype: str
        """
        
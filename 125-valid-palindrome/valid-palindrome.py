class Solution(object):
    def isPalindrome(self, s):
        s=s.lower()
        n=""
        for ch in s:
            if ch.isalnum():
                n+=ch
        return n==n[::-1]           



        """
        :type s: str
        :rtype: bool
        """
        
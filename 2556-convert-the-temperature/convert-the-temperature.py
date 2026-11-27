class Solution(object):
    def convertTemperature(self, c):
        f=((9*c)/5)+32.00
        k=c+273.15
        return [k,f]
        """
        :type celsius: float
        :rtype: List[float]
        """
        
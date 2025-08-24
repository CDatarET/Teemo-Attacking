class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        """
        :type timeSeries: List[int]
        :type duration: int
        :rtype: int
        """
        total = 0
        for i in range(len(timeSeries) - 1):
            if(timeSeries[i + 1] - timeSeries[i] > duration):
                total = total + duration
            else:
                total = total + (timeSeries[i + 1] - timeSeries[i])
        total = total + duration
        return(total)

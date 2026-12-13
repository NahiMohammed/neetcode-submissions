class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        time = 1 
        n = len(customers)
        i = 0
        total_time = 0  
        while i < n :
            start_time = max(time , customers[i][0])
            total_time+=(start_time+customers[i][1]-customers[i][0])
            time = start_time+customers[i][1]
            i+=1
        return total_time/n
        
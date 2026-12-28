class UndergroundSystem:
    def __init__(self):
        self.completed =defaultdict(lambda: [0, 0])
        self.in_routes  =defaultdict(list)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.in_routes[id].append((stationName,t))
        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        s , time_start = self.in_routes[id].pop()

        
        self.completed[(s,stationName)][0]+=t-time_start
        self.completed[(s,stationName)][1]+=1


    def getAverageTime(self, startStation: str, endStation: str) -> float:
        return self.completed[(startStation,endStation)][0]/self.completed[(startStation,endStation)][1]
    
        

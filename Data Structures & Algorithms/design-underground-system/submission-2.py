class UndergroundSystem:
    def __init__(self):
        self.completed = defaultdict(list)
        self.in_routes  =defaultdict(list)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.in_routes[id].append((stationName,t))
        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        s , time_start = self.in_routes[id].pop()

        self.completed[(s,stationName)].append(t-time_start)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        return sum(self.completed[(startStation,endStation)])/len(self.completed[(startStation,endStation)])
        

import heapq


tas = []
heapq.heappush(tas, 42) # O(log n)
heapq.heappush(tas, 17)
heapq.heappush(tas, 28)
heapq.heappush(tas, 36)
heapq.heappush(tas, 58)

print(tas)
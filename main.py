import heapq
def dijikstra(graph,start):
    distance = {node:float('inf') for node in graph}
    distance[start] = 0
    pq=[(0,start)]
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        if current_dist > distance[current_node]:
            continue
        for neighbor,weight in graph[current_node]:
            new_dist = current_dist + weight
            if new_dist<distance[neighbor]:
                distance[neighbor] = new_dist
                heapq.heappush(pq,(new_dist,neighbor))
    return distance
graph={
    "A": [('B',4), ('C',1)],
    "B": [('A',4), ('C',2)],
    "C": [('A',1), ('B',2), ('D',5)],
    "D": [('C',5)]
}
result = dijikstra(graph,"A")
print(result)
A - C = 1
C - B = 2  /// 3
A - B = 4 /// 4
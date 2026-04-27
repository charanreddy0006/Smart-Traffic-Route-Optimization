import heapq

# -------------------------------
# Graph (Road Network)
# -------------------------------
graph = {
    'A': {'B': 2, 'C': 6},
    'B': {'A': 2, 'D': 2},
    'C': {'A': 6, 'D': 1},
    'D': {'B': 2, 'C': 1}
}

# -------------------------------
# Dijkstra Algorithm (with path)
# -------------------------------
def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    return distances, previous


# -------------------------------
# Function to get path
# -------------------------------
def get_path(previous, start, end):
    path = []
    while end is not None:
        path.append(end)
        end = previous[end]
    path.reverse()
    return path


# -------------------------------
# Apply Traffic (increase weight)
# -------------------------------
def apply_traffic(graph):
    print("\nApplying traffic on road B-D...\n")
    graph['B']['D'] *= 3
    graph['D']['B'] *= 3
    return graph


# -------------------------------
# MAIN PROGRAM
# -------------------------------
print("===== ORIGINAL GRAPH =====")
print(graph)

# BEFORE TRAFFIC
distances, previous = dijkstra(graph, 'A')
path = get_path(previous, 'A', 'D')

print("\n--- BEFORE TRAFFIC ---")
print("Shortest Distance from A:", distances)
print("Best Path from A to D:", " -> ".join(path))

# APPLY TRAFFIC
graph = apply_traffic(graph)

# AFTER TRAFFIC
distances2, previous2 = dijkstra(graph, 'A')
path2 = get_path(previous2, 'A', 'D')

print("\n--- AFTER TRAFFIC ---")
print("Shortest Distance from A:", distances2)
print("Best Path from A to D:", " -> ".join(path2))
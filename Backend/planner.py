import os
import json
import heapq

def should_come_before(a, b):
    if a["deadline_hr"] != b["deadline_hr"]:
        return a["deadline_hr"] < b["deadline_hr"]
    return a["priority"] > b["priority"]

def merge_sort_parcels(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort_parcels(arr[:mid])
    right = merge_sort_parcels(arr[mid:])
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if should_come_before(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    while i < len(left):
        merged.append(left[i])
        i += 1
    while j < len(right):
        merged.append(right[j])
        j += 1
    return merged

def knapsack_01(parcels, capacity):
    n = len(parcels)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    for i in range(1, n + 1):
        wt = parcels[i - 1]["weight"]
        val = parcels[i - 1]["priority"]
        for w in range(capacity + 1):
            if wt <= w:
                dp[i][w] = max(dp[i - 1][w], val + dp[i - 1][w - wt])
            else:
                dp[i][w] = dp[i - 1][w]
    chosen = []
    w_rem = capacity
    for i in range(n, 0, -1):
        if dp[i][w_rem] != dp[i - 1][w_rem]:
            chosen.append(parcels[i - 1])
            w_rem -= parcels[i - 1]["weight"]
    chosen.reverse()
    return dp[n][capacity], chosen

def dijkstra(graph, start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, weight in graph.get(u, []):
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))
    return dist

def get_distance_matrix(graph, stops):
    matrix = {}
    for stop in stops:
        matrix[stop] = dijkstra(graph, stop)
    return matrix

def solve_tsp_nearest_neighbor(matrix, depot, customers):
    unvisited = list(set(customers))
    if depot in unvisited:
        unvisited.remove(depot)
    route = [depot]
    curr = depot
    total_km = 0
    while unvisited:
        next_stop = min(unvisited, key=lambda x: matrix[curr][x])
        total_km += matrix[curr][next_stop]
        route.append(next_stop)
        unvisited.remove(next_stop)
        curr = next_stop
    total_km += matrix[curr][depot]
    route.append(depot)
    return route, total_km

def main():
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_data.json")
    if not os.path.exists(data_path):
        data_path = "sample_data.json"
    with open(data_path, "r") as f:
        data = json.load(f)
    depot = data["depot"]
    capacity = data["vehicle_capacity_kg"]
    graph = data["city_graph"]
    parcels = data["parcels"]

    print("=== MINI COURIER PLANNER ===")
    print("Depot Location   :", depot)
    print("Truck Capacity   :", capacity, "kg")
    print("Incoming Parcels :", len(parcels))

    print("\n--- 1. Parcel Prioritization (Merge Sort) ---")
    sorted_parcels = merge_sort_parcels(parcels)
    for p in sorted_parcels:
        print(f"  {p['id']}: Dest={p['destination']}, Weight={p['weight']}kg, Priority={p['priority']}, Deadline={p['deadline_hr']}hr")

    print("\n--- 2. Box Filling (0/1 Knapsack DP) ---")
    best_value, packed_parcels = knapsack_01(sorted_parcels, capacity)
    packed_weight = sum(p["weight"] for p in packed_parcels)
    print(f"Selected {len(packed_parcels)} parcels (Total Weight: {packed_weight}/{capacity} kg, Total Priority: {best_value})")
    for p in packed_parcels:
        print(f"  Loaded {p['id']} -> {p['destination']} (Weight: {p['weight']}kg, Priority: {p['priority']})")

    print("\n--- 3. Shortest Road Paths (Dijkstra) ---")
    unique_stops = list(set([p["destination"] for p in packed_parcels]))
    all_stops = [depot] + unique_stops
    dist_matrix = get_distance_matrix(graph, all_stops)
    print("Pairwise distances between needed stops:")
    for a in all_stops:
        row = [f"{dist_matrix[a][b]}km" for b in all_stops]
        print(f"  {a:<14}: {', '.join(row)}")

    print("\n--- 4. Final Delivery Route (Nearest Neighbor TSP) ---")
    tour, total_dist = solve_tsp_nearest_neighbor(dist_matrix, depot, unique_stops)
    for i in range(len(tour) - 1):
        leg_dist = dist_matrix[tour[i]][tour[i + 1]]
        print(f"  Leg {i + 1}: {tour[i]} -> {tour[i + 1]} ({leg_dist} km)")
    print(f"Total Delivery Distance: {total_dist} km")
    print("Route Plan Complete.")

if __name__ == "__main__":
    main()

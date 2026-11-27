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

def merge_sort_with_trace(arr):
    steps = []

    def sort_recursive(sub):
        if len(sub) <= 1:
            return sub
        mid = len(sub) // 2
        left_ids = [p["id"] for p in sub[:mid]]
        right_ids = [p["id"] for p in sub[mid:]]
        steps.append({
            "phase": "Divide",
            "detail": f"Split [{', '.join(p['id'] for p in sub)}] into Left {left_ids} and Right {right_ids}"
        })
        left = sort_recursive(sub[:mid])
        right = sort_recursive(sub[mid:])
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
        steps.append({
            "phase": "Merge",
            "detail": f"Merged -> [{', '.join(p['id'] + '(' + str(p['deadline_hr']) + 'h/' + str(p['priority']) + ')' for p in merged)}]"
        })
        return merged

    sorted_result = sort_recursive(arr)
    return sorted_result, steps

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

def knapsack_01_with_trace(parcels, capacity):
    n = len(parcels)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    steps = []
    steps.append({
        "phase": "DP Init",
        "detail": f"Initialized DP table of size ({n + 1} rows x {capacity + 1} cols) for {n} parcels and {capacity} kg limit."
    })
    for i in range(1, n + 1):
        p = parcels[i - 1]
        wt = p["weight"]
        val = p["priority"]
        for w in range(capacity + 1):
            if wt <= w:
                dp[i][w] = max(dp[i - 1][w], val + dp[i - 1][w - wt])
            else:
                dp[i][w] = dp[i - 1][w]
        steps.append({
            "phase": "DP Row",
            "detail": f"Evaluated {p['id']} (wt={wt}kg, val={val}): best value at full capacity {capacity}kg is {dp[i][capacity]}."
        })
    chosen = []
    w_rem = capacity
    for i in range(n, 0, -1):
        p = parcels[i - 1]
        if dp[i][w_rem] != dp[i - 1][w_rem]:
            chosen.append(p)
            steps.append({
                "phase": "Backtrack",
                "detail": f"dp[{i}][{w_rem}]={dp[i][w_rem]} != dp[{i-1}][{w_rem}]={dp[i-1][w_rem]} -> INCLUDE {p['id']} ({p['weight']}kg). Remaining cap: {w_rem - p['weight']}kg."
            })
            w_rem -= p["weight"]
        else:
            steps.append({
                "phase": "Backtrack",
                "detail": f"dp[{i}][{w_rem}] == dp[{i-1}][{w_rem}] ({dp[i][w_rem]}) -> SKIP {p['id']} ({p['weight']}kg)."
            })
    chosen.reverse()
    return dp[n][capacity], chosen, steps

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

def dijkstra_with_trace(graph, start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    steps = []
    steps.append({
        "phase": "Init",
        "detail": f"Source = {start} (dist=0), all other {len(graph) - 1} nodes set to Infinity."
    })
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        relaxed = []
        for v, weight in graph.get(u, []):
            if dist[u] + weight < dist[v]:
                old_d = "inf" if dist[v] == float("inf") else f"{dist[v]}km"
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))
                relaxed.append(f"{v}: {old_d} -> {dist[v]}km")
        if relaxed:
            steps.append({
                "phase": "Relax",
                "detail": f"Popped {u} ({d}km) -> Updated {', '.join(relaxed)}"
            })
    return dist, steps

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

def solve_tsp_with_trace(matrix, depot, customers):
    unvisited = list(set(customers))
    if depot in unvisited:
        unvisited.remove(depot)
    route = [depot]
    curr = depot
    total_km = 0
    steps = []
    step_num = 1
    while unvisited:
        candidates = [f"{c} ({matrix[curr][c]}km)" for c in unvisited]
        next_stop = min(unvisited, key=lambda x: matrix[curr][x])
        leg_dist = matrix[curr][next_stop]
        total_km += leg_dist
        steps.append({
            "phase": f"Hop {step_num}",
            "detail": f"At {curr}: evaluated [{', '.join(candidates)}] -> Picked nearest: {next_stop} (+{leg_dist}km, cumulative: {total_km}km)."
        })
        route.append(next_stop)
        unvisited.remove(next_stop)
        curr = next_stop
        step_num += 1
    ret_dist = matrix[curr][depot]
    total_km += ret_dist
    route.append(depot)
    steps.append({
        "phase": f"Hop {step_num}",
        "detail": f"All stops visited. Returning from {curr} to {depot} (+{ret_dist}km). Final Circuit: {total_km}km."
    })
    return route, total_km, steps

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

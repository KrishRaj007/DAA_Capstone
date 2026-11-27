import random
import time
import matplotlib.pyplot as plt
from planner import merge_sort_parcels, knapsack_01, dijkstra, solve_tsp_nearest_neighbor

def create_random_test_data(num_parcels, num_cities):
    cities = [f"City_{i}" for i in range(num_cities)]
    depot = "Depot"
    graph = {depot: []}
    for c in cities:
        graph[c] = []
    nodes = [depot] + cities
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if random.random() < 0.6 or abs(i - j) == 1:
                cost = random.randint(3, 30)
                graph[nodes[i]].append([nodes[j], cost])
                graph[nodes[j]].append([nodes[i], cost])
    parcels = []
    for i in range(num_parcels):
        parcels.append({
            "id": f"PKG_{i}",
            "destination": random.choice(cities),
            "weight": random.randint(1, 15),
            "priority": random.randint(10, 100),
            "deadline_hr": random.randint(1, 8)
        })
    truck_capacity = num_parcels * 4
    return depot, graph, parcels, truck_capacity

def run_benchmarks():
    dataset_sizes = [10, 50, 100, 200, 400, 800, 1200]
    time_sort = []
    time_knap = []
    time_dijk = []
    time_tsp = []

    print("Running performance benchmark on different dataset sizes...")
    print(f"{'N':<8} | {'MergeSort':<12} | {'Knapsack':<12} | {'Dijkstra':<12} | {'TSP'}")
    print("-" * 55)

    for n in dataset_sizes:
        num_cities = max(5, n // 10)
        depot, graph, parcels, cap = create_random_test_data(n, num_cities)

        start = time.perf_counter()
        sorted_p = merge_sort_parcels(parcels)
        t_sort = time.perf_counter() - start
        time_sort.append(t_sort)

        start = time.perf_counter()
        val, chosen = knapsack_01(sorted_p, cap)
        t_knap = time.perf_counter() - start
        time_knap.append(t_knap)

        unique_stops = list(set([p["destination"] for p in chosen]))
        stops = [depot] + unique_stops

        start = time.perf_counter()
        matrix = {}
        for s in stops:
            matrix[s] = dijkstra(graph, s)
        t_dijk = time.perf_counter() - start
        time_dijk.append(t_dijk)

        start = time.perf_counter()
        solve_tsp_nearest_neighbor(matrix, depot, unique_stops)
        t_tsp = time.perf_counter() - start
        time_tsp.append(t_tsp)

        print(f"{n:<8} | {t_sort:<12.5f} | {t_knap:<12.5f} | {t_dijk:<12.5f} | {t_tsp:.5f}s")

    plt.figure(figsize=(9, 5.5))
    plt.plot(dataset_sizes, time_sort, marker='o', label='Merge Sort O(N log N)', color='royalblue')
    plt.plot(dataset_sizes, time_knap, marker='s', label='0/1 Knapsack O(N*W)', color='darkorange')
    plt.plot(dataset_sizes, time_dijk, marker='^', label='Dijkstra O((V+E) log V)', color='forestgreen')
    plt.plot(dataset_sizes, time_tsp, marker='d', label='TSP Nearest Neighbor O(K^2)', color='crimson')

    plt.title("Algorithm Runtime Comparison as Input Size Grows")
    plt.xlabel("Number of Parcels (N)")
    plt.ylabel("Execution Time (seconds)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("runtime_analysis.png", dpi=200)
    plt.close()
    print("Done! Saved plot to runtime_analysis.png")

if __name__ == "__main__":
    run_benchmarks()

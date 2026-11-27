# CAPSTONE PROJECT REPORT

# Mini-Courier Planner
**An Algorithmic Logistics Scheduling and Route Optimization Prototype**

---

### Student & Course Information
- **Student Name**: Krish Raj
- **Roll No / Enrollment**: 2501010239
- **Programme & Branch**: B.Tech CSE Core (3rd Semester)
- **Course**: Design & Analysis of Algorithms (ETCCDA302)
- **Faculty In-Charge**: Dr. Shweta Agarwal
- **Institution**: School of Engineering & Technology, K.R. Mangalam University, Gurugram

---

## 1. Introduction & Motivation

Every morning in courier hubs like Amazon, Delhivery, or Blue Dart, dispatchers deal with a very practical headache: hundreds of packages arrive with different deadlines, priority ratings, and weights. However, each delivery van has a fixed physical weight capacity. A single vehicle cannot carry everything in one trip, nor can a driver visit customer destinations in a random, zig-zag sequence without burning extra fuel and missing tight delivery deadlines.

In this capstone project, I developed an integrated Python prototype that automates this dispatch workflow. Rather than guessing or using ad-hoc decisions, the system brings together four core algorithms from our DAA syllabus:
1. **Merge Sort (Divide and Conquer)**: Sorts incoming parcels based on delivery deadlines and priority scores.
2. **0/1 Knapsack (Dynamic Programming)**: Selects the optimal combination of parcels that maximizes delivery priority without exceeding the van's weight limit.
3. **Dijkstra's Algorithm (Greedy Search)**: Finds the true shortest road path between any two locations across the city road graph.
4. **Nearest-Neighbor TSP (Heuristic Approximation)**: Chains the delivery stops into a practical, closed-loop driving route that starts and ends at the central depot.

---

## 2. System Architecture & Workflow

The system is organized into clean, sequential phases where the output of one algorithm feeds directly into the next:

```mermaid
flowchart TD
    A["Raw Parcels Manifest<br/>(Weight, Priority, Deadline, Destination)"] --> B["Phase 2: Merge Sort<br/>(Prioritize by Deadline & Score)"]
    B --> C["Phase 2: 0/1 Knapsack DP<br/>(Pick best parcels within 45 kg limit)"]
    C -->|Selected Parcels| D["Phase 3: Road Network Graph<br/>(City Intersections & Road Distances)"]
    D --> E["Phase 3: Dijkstra's Algorithm<br/>(All-pairs Shortest Distances)"]
    E --> F["Phase 3: Nearest-Neighbor TSP<br/>(Greedy Minimum Distance Loop)"]
    F --> G["Final Output<br/>(Van Manifest + 34 km Delivery Route)"]
```

---

## 3. Phase 1 & 2: Prioritizing and Packing Parcels

### 3.1 Parcel Prioritization via Merge Sort
Before allocating truck space, incoming parcels are sorted to prioritize urgent deliveries. The sorting criteria are:
1. **Primary Key**: `deadline_hr` (ascending) — packages due in 1 hour are dispatched before packages due in 4 hours.
2. **Secondary Key**: `priority` (descending) — if two packages have the exact same deadline, the higher-priority parcel comes first.

I implemented Merge Sort for this step. Because Merge Sort is a divide-and-conquer algorithm that operates by repeatedly halving the list and merging sorted sublists, it guarantees a stable $\mathcal{O}(n \log n)$ time complexity across best, average, and worst cases.

### 3.2 Cargo Optimization via 0/1 Knapsack Dynamic Programming
Parcels are physical, discrete items—we cannot cut a parcel into pieces to fit the remaining space in a van. This rules out greedy heuristics (which only work for Fractional Knapsack) because greedily selecting high-value, heavy items can block better overall combinations.

I modeled this as a 0/1 Knapsack problem using a 2D Dynamic Programming table `dp[i][w]`, where:
- Rows (`i`) represent parcels evaluated up to item $i$.
- Columns (`w`) represent truck capacity from $0\text{ kg}$ up to $45\text{ kg}$.

**Recurrence Relation**:
$$\text{dp}[i][w] = \begin{cases} 
\text{dp}[i-1][w], & \text{if } w_i > w \\ 
\max\Big(\text{dp}[i-1][w],\; v_i + \text{dp}[i-1][w - w_i]\Big), & \text{if } w_i \le w 
\end{cases}$$

Once the table is computed, the algorithm backtracks from $\text{dp}[n][45]$ to extract the selected items.

**Test Run Results**:
From 10 incoming packages weighing a total of 117 kg:
- The algorithm packed **5 parcels**: `P103`, `P109`, `P101`, `P110`, and `P105`.
- **Total Weight Loaded**: **44 kg / 45 kg** (97.7% van capacity utilization).
- **Optimal Priority Score**: **335**.

---

## 4. Phase 3: Shortest Road Paths & Delivery Route Planning

### 4.1 Dijkstra's Shortest Path Algorithm
The selected parcels require delivery to 4 distinct city sectors: *Sector 14, Udyog Vihar, Cyber Hub, and Ambience Mall*. The city road network is represented as an adjacency list graph with non-negative road distances.

Because physical road distances cannot be negative, Dijkstra's algorithm with a Python `heapq` (binary min-heap) was used. It finds the shortest path from the Central Depot to all required destinations in $\mathcal{O}((V + E) \log V)$ time.

**Pairwise Shortest Distances (in km)**:
- Central Depot $\rightarrow$ Sector 14: **5 km**
- Sector 14 $\rightarrow$ Udyog Vihar: **11 km**
- Udyog Vihar $\rightarrow$ Cyber Hub: **3 km**
- Cyber Hub $\rightarrow$ Ambience Mall: **4 km**
- Ambience Mall $\rightarrow$ Central Depot: **11 km**

### 4.2 Route Sequencing via Nearest-Neighbor TSP
Finding the mathematically optimal path visiting all stops is the Traveling Salesperson Problem (TSP), which is NP-Hard ($\mathcal{O}(2^k k^2)$ using Held-Karp dynamic programming). Running an exact exponential algorithm on a dispatch system that needs instant results is impractical.

Instead, I implemented the **Greedy Nearest-Neighbor heuristic**:
1. The driver starts at `Central Depot`.
2. Evaluates the distance to all unvisited customer stops and drives to the closest one (`Sector 14`, 5 km).
3. From `Sector 14`, finds the next closest unvisited destination (`Udyog Vihar`, 11 km).
4. Continues greedily to `Cyber Hub` (3 km) and `Ambience Mall` (4 km).
5. Once all customer stops are visited, returns directly to `Central Depot` (11 km).

**Total Delivery Circuit**: **34.0 km**.

---

## 5. Phase 4: Performance Testing & Scalability

To examine how each component behaves as the problem size expands, I wrote a benchmarking module that generates synthetic city networks and parcel lists for $N = 10, 50, 100, 200, 400, 800, 1200$ parcels. Execution times were recorded using Python's high-precision `time.perf_counter()`.

### Benchmark Execution Times

| Parcels ($N$) | Merge Sort (s) | 0/1 Knapsack (s) | Dijkstra Matrix (s) | Nearest-Neighbor TSP (s) |
|:---:|:---:|:---:|:---:|:---:|
| **10** | 0.00004 | 0.00013 | 0.00009 | 0.00003 |
| **50** | 0.00014 | 0.00197 | 0.00005 | 0.00001 |
| **100** | 0.00019 | 0.00849 | 0.00018 | 0.00002 |
| **200** | 0.00042 | 0.03140 | 0.00100 | 0.00005 |
| **400** | 0.00107 | 0.19116 | 0.00702 | 0.00014 |
| **800** | 0.00211 | 0.60867 | 0.04586 | 0.00047 |
| **1200** | 0.00347 | 1.33174 | 0.12011 | 0.00156 |

### Observations:
1. **Merge Sort** and **Nearest-Neighbor TSP** are blisteringly fast, taking less than 4 milliseconds even at $N = 1200$ items.
2. **0/1 Knapsack** accounts for the largest proportion of total runtime as $N$ grows, matching its theoretical $\mathcal{O}(N \cdot W)$ pseudo-polynomial scaling.
3. **Dijkstra's Algorithm** scales efficiently with min-heap priority queues, evaluating all-pairs paths in fractions of a second.

---

## 6. Conclusion & Practical Learnings

This capstone project provided an excellent hands-on opportunity to integrate several theoretical topics from our Design & Analysis of Algorithms course into a single working program:
- **Divide and Conquer** allowed clean, stable parcel prioritization.
- **Dynamic Programming** guaranteed optimal cargo packing where simple greedy heuristics fail.
- **Greedy Graph Algorithms** computed shortest real-world road distances.
- **Approximation Heuristics** provided a practical, instant solution to an otherwise intractable NP-Hard routing problem.

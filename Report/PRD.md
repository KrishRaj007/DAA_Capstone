# Product Requirements Document (PRD)

## Project: Mini-Courier Planner
**Course**: Design & Analysis of Algorithms (ETCCDA302)  
**Institution**: K.R. Mangalam University  
**Target Platform**: Python 3.x  

---

### 1. Overview & Objective
The Mini-Courier Planner is an intelligent logistics planning prototype that automates the dispatch workflow for daily package delivery. Given incoming parcels with varying weights, priorities, deadlines, and delivery points across a road network, the system produces:
1. An urgency-prioritized parcel queue.
2. An optimal truck-packing manifest constrained by vehicle weight capacity.
3. An efficient delivery route starting and terminating at the central depot.
4. Empirical runtime metrics comparing the execution complexities of the core algorithms.

---

### 2. Algorithmic Modules & Specifications

#### 2.1 Parcel Prioritization (Phase 2)
- **Input**: List of parcels with attributes `id`, `destination`, `weight`, `priority`, and `deadline`.
- **Method**: Merge Sort algorithm applied recursively to sort parcels by deadline ascending and priority descending.
- **Complexity**: $\mathcal{O}(n \log n)$ time, $\mathcal{O}(n)$ space.

#### 2.2 Box Filling / Knapsack Optimization (Phase 2)
- **Input**: Sorted parcel list, integer truck capacity $W$.
- **Method**: 0/1 Knapsack using dynamic programming table. Parcels are indivisible units.
- **Recurrence**:
  $$\text{dp}[i][w] = \max(\text{dp}[i-1][w],\; \text{value}[i-1] + \text{dp}[i-1][w - \text{weight}[i-1]])$$
- **Output**: Maximum priority score achieved and exact list of selected parcel IDs obtained via backtracking.
- **Complexity**: $\mathcal{O}(n \cdot W)$ time, $\mathcal{O}(n \cdot W)$ space.

#### 2.3 Shortest Path Computation (Phase 3)
- **Input**: City road network represented as a weighted undirected graph (Adjacency List).
- **Method**: Dijkstra's algorithm utilizing a priority queue (min-heap) to calculate all-pairs shortest paths among the depot and delivery destinations.
- **Complexity**: $\mathcal{O}((V + E) \log V)$ time per source node.

#### 2.4 Route Planning & TSP Approximation (Phase 3)
- **Input**: Set of destinations corresponding to selected parcels, distance matrix from Dijkstra.
- **Method**: Greedy Nearest-Neighbor Traveling Salesperson heuristic starting at `Depot`, visiting closest unvisited customer stop, and returning to `Depot`.
- **Complexity**: $\mathcal{O}(k^2)$ where $k \le V$ is the number of delivery stops.

#### 2.5 Performance Benchmarking (Phase 4)
- **Input**: Scaled synthetic datasets with $n \in [10, 50, 100, 250, 500, 1000]$.
- **Method**: Capture wall-clock duration of each component using high-resolution monotonic timers.
- **Output**: Tabulated execution times and exported line charts (`runtime_analysis.png`).

---

### 3. File Structure
```text
DAA Capstone/
├── PRD.md
├── sample_data.json
├── planner.py
├── benchmark.py
├── README.md
└── runtime_analysis.png
```

---

### 4. Acceptance Criteria
1. System successfully executes all 5 phases without errors.
2. Van weight capacity is never exceeded by selected parcels.
3. Every selected package is visited exactly once in the generated route.
4. Generated charts show empirical scaling matching theoretical $\mathcal{O}(\cdot)$ predictions.
5. Zero comments in any Python source files as strictly mandated.

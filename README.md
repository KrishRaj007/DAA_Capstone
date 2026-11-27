# Mini-Courier Planner (DAA Capstone Project)

**Course**: Design & Analysis of Algorithms (ETCCDA302)  
**Program**: B.Tech CSE  
**Assessment Type**: Coding-based Capstone Assessment (100 Marks scaled to 10)  

---

## 1. Project Directory Structure

All files have been organized into clean, categorized directories:

```text
DAA Capstone/
│
├── Backend/
│   ├── app.py                        # Flask REST API server (connected to Frontend)
│   ├── planner.py                    # Main algorithmic pipeline (Merge Sort, Knapsack, Dijkstra, TSP)
│   ├── benchmark.py                  # Performance benchmark across N = 10..1200
│   ├── sample_data.json              # Road network topology & parcel dataset
│   ├── draw_visual_outputs.py        # Generates route & system flowchart images
│   ├── generate_docx.py              # Compiles and formats Word report (.docx)
│   └── create_flowchart.py           # Matplotlib architecture flowchart generator
│
├── Frontend/
│   ├── index.html                    # Real-time Dispatch Dashboard (20 standard components)
│   ├── style.css                     # Design System (Inter font, 8px radius, Dark mode, Print)
│   └── script.js                     # Real-time optimization, API calls & client fallback
│
├── Flowcharts/
│   ├── system_flowchart.png          # End-to-end system architecture flowchart
│   └── delivery_route_flowchart.png  # Turn-by-turn 34 km delivery circuit flowchart
│
├── Screenshots/
│   └── runtime_analysis.png          # Empirical runtime comparison chart (4 algorithms)
│
├── Report/
│   ├── Mini_Courier_Planner_Final_Report.docx  # Official formatted Word report
│   ├── PROJECT_REPORT.md             # Complete academic Markdown report
│   ├── FINAL_OUTPUT.md               # Final operational manifest & driving log
│   └── PRD.md                        # Product Requirements Document
│
└── README.md                         # Quickstart guide & repository index
```

---

## 2. Algorithmic Breakdown & Theoretical Complexity

| Phase | Component | Algorithmic Paradigm | Time Complexity | Space Complexity | Justification |
|---|---|---|:---:|:---:|---|
| **Phase 2** | Parcel Prioritization | Divide & Conquer (Merge Sort) | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | Stable multi-key sorting (deadline & priority) with guaranteed $\mathcal{O}(n \log n)$ worst-case. |
| **Phase 2** | Cargo Packing | Dynamic Programming (0/1 Knapsack) | $\mathcal{O}(n \cdot W)$ | $\mathcal{O}(n \cdot W)$ | Discrete packages cannot be sliced. DP guarantees global optimum where Greedy fails. |
| **Phase 3** | Road Shortest Paths | Greedy Graph Search (Dijkstra) | $\mathcal{O}((V + E) \log V)$ | $\mathcal{O}(V)$ | Physical road distances are non-negative ($w \ge 0$). Binary min-heap guarantees fast lookup. |
| **Phase 3** | Delivery Route Planning | Heuristic Approximation (Nearest Neighbor TSP) | $\mathcal{O}(k^2)$ | $\mathcal{O}(k)$ | Exact TSP is NP-Hard ($\mathcal{O}(2^k k^2)$). Greedy heuristic produces practical routes in milliseconds. |

---

## 3. How to Run the System

### 1. Run the Web Application (Frontend + Backend)
Start the Flask backend server:
```bash
python Backend/app.py
```
Then open your web browser at:
```text
http://127.0.0.1:5000
```
*(Or open `Frontend/index.html` directly in any web browser).*

### 2. Run Algorithmic Console Pipeline (Phases 1–3)
```bash
python Backend/planner.py
```

### 3. Run Benchmark Testing & Generate Plots (Phase 4)
```bash
python Backend/benchmark.py
```
*(Exports plot to `Screenshots/runtime_analysis.png`).*

### 4. Re-generate Visual Flowcharts
```bash
python Backend/draw_visual_outputs.py
```
*(Saves to `Flowcharts/system_flowchart.png` and `Flowcharts/delivery_route_flowchart.png`).*

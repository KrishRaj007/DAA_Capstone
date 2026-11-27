# FINAL DELIVERY OUTPUT & DISPATCH MANIFEST

**Project**: Mini-Courier Planner (ETCCDA302)  
**Student**: Krish Raj (2501010239) — B.Tech CSE Core (3rd Sem)  
**Faculty In-Charge**: Dr. Shweta Agarwal  
**Institution**: K.R. Mangalam University, Gurugram  

---

## 1. Executive Summary of Results
Out of 10 incoming parcels weighing **117 kg**, the system packed the delivery van to **44 kg out of 45 kg capacity (97.7%)**, achieving a maximum priority score of **335**, and generated a turn-by-turn route covering **34.0 km** with zero backtracking.

---

## 2. Van Cargo Packing Manifest (Phase 2 Output)

| Stop # | Parcel ID | Destination | Weight (kg) | Priority Score | Delivery Deadline | Status |
|:---:|:---:|---|:---:|:---:|:---:|:---:|
| 1 | **P103** | Sector 14 | 8 | 60 | 1 Hour | **LOADED** |
| 2 | **P109** | Udyog Vihar | 5 | 40 | 1 Hour | **LOADED** |
| 3 | **P101** | Cyber Hub | 12 | 85 | 2 Hours | **LOADED** |
| 3 | **P110** | Cyber Hub | 9 | 80 | 2 Hours | **LOADED** |
| 4 | **P105** | Ambience Mall | 10 | 70 | 2 Hours | **LOADED** |

- **Total Weight Loaded**: **44 kg / 45 kg**
- **Optimal Priority Score**: **335 points**
- **Unloaded Parcels (Deferred to Shift 2)**: P102 (18kg), P104 (15kg), P106 (14kg), P107 (7kg), P108 (20kg) = 73 kg.

---

## 3. Turn-by-Turn Delivery Route Flowchart (Phase 3 Output)

```mermaid
flowchart LR
    A["Central Depot<br/>(START)"] -->|"5 km"| B["Stop 1: Sector 14<br/>(Drop: P103, 8kg)"]
    B -->|"11 km"| C["Stop 2: Udyog Vihar<br/>(Drop: P109, 5kg)"]
    C -->|"3 km"| D["Stop 3: Cyber Hub<br/>(Drop: P101 & P110, 21kg)"]
    D -->|"4 km"| E["Stop 4: Ambience Mall<br/>(Drop: P105, 10kg)"]
    E -->|"11 km (Return)"| A
```

### Turn-by-Turn Driving Log:
1. **Departure from Central Depot** at 09:00 AM.
2. **Drive 5 km** along MG Road connector to **Sector 14** $\rightarrow$ Deliver Parcel **P103** (Deadline: 1 hr met).
3. **Drive 11 km** to **Udyog Vihar** $\rightarrow$ Deliver Parcel **P109** (Deadline: 1 hr met).
4. **Drive 3 km** to **Cyber Hub** $\rightarrow$ Deliver Parcels **P101** and **P110** (Deadline: 2 hr met).
5. **Drive 4 km** to **Ambience Mall** $\rightarrow$ Deliver Parcel **P105** (Deadline: 2 hr met).
6. **Drive 11 km** along highway back to **Central Depot** $\rightarrow$ Return at Central Hub.

- **Total Distance Traveled**: **34.0 km**
- **Fuel / Route Efficiency**: **100% (No criss-cross or repeated road segments)**

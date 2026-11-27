import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_system_flowchart():
    fig, ax = plt.subplots(figsize=(11, 6), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7)

    box_blue = dict(boxstyle="round,pad=0.5", fc="aliceblue", ec="dodgerblue", lw=1.5)
    box_yellow = dict(boxstyle="round,pad=0.5", fc="lightyellow", ec="goldenrod", lw=1.5)
    box_green = dict(boxstyle="round,pad=0.5", fc="honeydew", ec="forestgreen", lw=1.5)

    nodes = [
        ("1. Input Data\n10 Parcels (117 kg)\nCity Road Graph", 1.8, 5.2, box_blue),
        ("2. Merge Sort\nOrder by Deadline (asc)\n& Priority (desc)", 5.5, 5.2, box_blue),
        ("3. 0/1 Knapsack (DP)\nSelect optimal parcels\nfit in 45 kg van limit", 9.2, 5.2, box_yellow),
        ("4. Dijkstra's Algorithm\nCalculate shortest road\npaths between stops", 9.2, 2.0, box_blue),
        ("5. Nearest-Neighbor TSP\nOrder stops in minimum\ndistance circuit loop", 5.5, 2.0, box_blue),
        ("6. Final Output\n5 Parcels Packed (44 kg)\n34 km Delivery Tour", 1.8, 2.0, box_green)
    ]

    for label, x, y, style in nodes:
        ax.text(x, y, label, ha="center", va="center", fontsize=9.5, fontweight="bold", bbox=style)

    arrow = dict(arrowstyle="->", lw=2, color="dimgray")
    ax.annotate("", xy=(3.8, 5.2), xytext=(3.1, 5.2), arrowprops=arrow)
    ax.annotate("", xy=(7.4, 5.2), xytext=(6.9, 5.2), arrowprops=arrow)
    ax.annotate("", xy=(9.2, 3.0), xytext=(9.2, 4.2), arrowprops=arrow)
    ax.annotate("", xy=(7.2, 2.0), xytext=(7.8, 2.0), arrowprops=arrow)
    ax.annotate("", xy=(3.5, 2.0), xytext=(4.0, 2.0), arrowprops=arrow)

    plt.title("Mini-Courier Planner: Algorithmic Architecture Flowchart", fontsize=14, fontweight="bold", pad=20)
    plt.tight_layout()
    plt.savefig("system_flowchart.png", bbox_inches="tight")
    plt.close()

def draw_route_flowchart():
    fig, ax = plt.subplots(figsize=(12, 4.5), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 5)

    depot_style = dict(boxstyle="round,pad=0.6", fc="lavender", ec="darkslateblue", lw=2)
    stop_style = dict(boxstyle="round,pad=0.6", fc="aliceblue", ec="dodgerblue", lw=1.8)

    stops = [
        ("Central Depot\n[START]\nTime: 09:00 AM", 1.5, 2.5, depot_style),
        ("Stop 1: Sector 14\nParcel: P103 (8kg)\nDeadline: 1 hr", 4.3, 2.5, stop_style),
        ("Stop 2: Udyog Vihar\nParcel: P109 (5kg)\nDeadline: 1 hr", 7.2, 2.5, stop_style),
        ("Stop 3: Cyber Hub\nParcels: P101, P110 (21kg)\nDeadline: 2 hr", 10.3, 2.5, stop_style),
        ("Stop 4: Ambience Mall\nParcel: P105 (10kg)\nDeadline: 2 hr", 13.5, 2.5, stop_style)
    ]

    for label, x, y, style in stops:
        ax.text(x, y, label, ha="center", va="center", fontsize=8.5, fontweight="bold", bbox=style)

    arrow_fwd = dict(arrowstyle="->", lw=2, color="forestgreen")
    ax.annotate("5 km", xy=(3.0, 2.5), xytext=(2.4, 2.5), arrowprops=arrow_fwd, ha="center", va="bottom", fontsize=9, fontweight="bold", color="darkgreen")
    ax.annotate("11 km", xy=(5.8, 2.5), xytext=(5.3, 2.5), arrowprops=arrow_fwd, ha="center", va="bottom", fontsize=9, fontweight="bold", color="darkgreen")
    ax.annotate("3 km", xy=(8.8, 2.5), xytext=(8.3, 2.5), arrowprops=arrow_fwd, ha="center", va="bottom", fontsize=9, fontweight="bold", color="darkgreen")
    ax.annotate("4 km", xy=(11.9, 2.5), xytext=(11.4, 2.5), arrowprops=arrow_fwd, ha="center", va="bottom", fontsize=9, fontweight="bold", color="darkgreen")

    ax.annotate(
        "Return Trip: 11 km back to Depot",
        xy=(1.5, 1.6), xytext=(13.5, 1.6),
        arrowprops=dict(arrowstyle="->", lw=2, color="crimson", connectionstyle="arc3,rad=-0.25"),
        ha="center", va="top", fontsize=9.5, fontweight="bold", color="crimson"
    )

    plt.title("Final Output: Optimal Delivery Route & Parcel Drop Flowchart (Total: 34 km)", fontsize=13, fontweight="bold", pad=20)
    plt.tight_layout()
    plt.savefig("delivery_route_flowchart.png", bbox_inches="tight")
    plt.close()

if __name__ == "__main__":
    draw_system_flowchart()
    draw_route_flowchart()

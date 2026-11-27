import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_flowchart():
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)

    box_style = dict(boxstyle="round,pad=0.5", fc="aliceblue", ec="dodgerblue", lw=1.5)
    decision_style = dict(boxstyle="round,pad=0.5", fc="lightyellow", ec="goldenrod", lw=1.5)
    result_style = dict(boxstyle="round,pad=0.5", fc="honeydew", ec="forestgreen", lw=1.5)

    steps = [
        ("1. Input Data\nParcels, Road Graph, Truck Capacity (45kg)", 1.5, 5.5, box_style),
        ("2. Merge Sort\nOrder by Deadline (asc) & Priority (desc)", 5.0, 5.5, box_style),
        ("3. 0/1 Knapsack (DP)\nSelect best parcels within 45kg limit", 8.5, 5.5, decision_style),
        ("4. Dijkstra's Algorithm\nCalculate shortest road paths to stops", 8.5, 2.2, box_style),
        ("5. Nearest-Neighbor TSP\nOrder delivery stops in shortest loop", 5.0, 2.2, box_style),
        ("6. Final Output\nPacked Manifest & Route (34 km total)", 1.5, 2.2, result_style)
    ]

    for text, x, y, style in steps:
        ax.text(x, y, text, ha="center", va="center", fontsize=9.5, fontweight="medium", bbox=style)

    arrow_props = dict(arrowstyle="->", lw=1.8, color="dimgray")
    ax.annotate("", xy=(3.4, 5.5), xytext=(2.9, 5.5), arrowprops=arrow_props)
    ax.annotate("", xy=(6.9, 5.5), xytext=(6.5, 5.5), arrowprops=arrow_props)
    ax.annotate("", xy=(8.5, 3.1), xytext=(8.5, 4.7), arrowprops=arrow_props)
    ax.annotate("", xy=(6.6, 2.2), xytext=(7.1, 2.2), arrowprops=arrow_props)
    ax.annotate("", xy=(3.0, 2.2), xytext=(3.5, 2.2), arrowprops=arrow_props)

    plt.title("Mini-Courier Planner: End-to-End System Architecture", fontsize=13, fontweight="bold", pad=20, color="black")
    plt.tight_layout()
    plt.savefig("system_flowchart.png", bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    draw_flowchart()

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def create_complete_report():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_univ = title_p.add_run("K.R. MANGALAM UNIVERSITY, GURUGRAM\n")
    run_univ.font.name = "Arial"
    run_univ.font.size = Pt(14)
    run_univ.font.bold = True
    run_univ.font.color.rgb = RGBColor(26, 82, 118)

    run_dept = title_p.add_run("SCHOOL OF ENGINEERING & TECHNOLOGY\nDEPARTMENT OF COMPUTER SCIENCE & ENGINEERING\n\n")
    run_dept.font.name = "Arial"
    run_dept.font.size = Pt(11)
    run_dept.font.bold = True

    proj_p = doc.add_paragraph()
    proj_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_proj = proj_p.add_run("CAPSTONE PROJECT REPORT\nMINI-COURIER PLANNER\n\n")
    run_proj.font.name = "Arial"
    run_proj.font.size = Pt(18)
    run_proj.font.bold = True
    run_proj.font.color.rgb = RGBColor(21, 67, 96)

    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    details = [
        ("Student Name:", "Krish Raj"),
        ("Enrollment / Roll No:", "2501010239"),
        ("Programme & Branch:", "B.Tech CSE Core (3rd Semester)"),
        ("Course Title & Code:", "Design & Analysis of Algorithms (ETCCDA302)"),
        ("Faculty In-Charge:", "Dr. Shweta Agarwal")
    ]
    for idx, (label, val) in enumerate(details):
        r = meta_table.rows[idx]
        cell_lbl, cell_val = r.cells[0], r.cells[1]
        p_lbl = cell_lbl.paragraphs[0]
        r_lbl = p_lbl.add_run(label)
        r_lbl.bold = True
        r_lbl.font.size = Pt(10.5)
        p_val = cell_val.paragraphs[0]
        r_val = p_val.add_run(val)
        r_val.font.size = Pt(10.5)
        cell_lbl.width = Inches(2.2)
        cell_val.width = Inches(4.0)

    doc.add_paragraph("\n")
    doc.add_page_break()

    doc.add_heading("1. Introduction & Motivation", level=1)
    doc.add_paragraph(
        "Every morning in real-world delivery hubs like Amazon, Delhivery, or Blue Dart, logistics managers face a practical dilemma: "
        "hundreds of packages arrive with different deadlines, priority ratings, and weights. However, each delivery van has a fixed physical "
        "weight capacity. Drivers cannot take every package on a single trip, nor can they visit customer destinations in a random order "
        "without wasting excessive fuel and missing tight delivery windows."
    )
    doc.add_paragraph(
        "In this capstone project, I built a prototype system in Python that automates this entire daily workflow. "
        "Instead of relying on guesswork, the system combines four fundamental algorithmic techniques studied in our DAA course: "
        "Divide and Conquer (Merge Sort) for sorting urgency, Dynamic Programming (0/1 Knapsack) for truck packing, "
        "Greedy Graph Search (Dijkstra's Algorithm) for calculating actual road distances, and Heuristic Approximation (Nearest-Neighbor TSP) "
        "for planning the driver's delivery loop."
    )

    doc.add_heading("2. System Architecture & Workflow Flowchart", level=1)
    doc.add_paragraph(
        "The system processes the problem in clean sequential phases. The end-to-end architecture is visualized below:"
    )
    if os.path.exists("system_flowchart.png"):
        doc.add_picture("system_flowchart.png", width=Inches(6.2))
        doc.add_paragraph("Figure 1: Complete System Processing Pipeline Flowchart").alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("3. Phase 1 & 2: Prioritizing and Packing Parcels", level=1)
    doc.add_paragraph(
        "The first step is ranking parcels by urgency. I used Merge Sort with a custom comparison rule: parcels with earlier delivery deadlines "
        "are placed first. If two parcels share the same deadline, the one with the higher priority score takes precedence. "
        "Merge Sort was selected because it guarantees O(N log N) performance in all scenarios without the worst-case O(N^2) risk of Quicksort."
    )
    doc.add_paragraph(
        "Next, the system solves the truck-loading problem. Because parcels are solid physical boxes, we cannot take a fraction of a box—each package "
        "is either loaded entirely (1) or left for the next trip (0). Therefore, a greedy value-to-weight heuristic fails to guarantee optimal packing. "
        "I formulated this as a 0/1 Knapsack problem solved via Dynamic Programming using a 2D table dp[i][w]. "
        "For our test dataset (10 parcels, total weight 117 kg, vehicle capacity 45 kg), the algorithm evaluated all subproblems and selected "
        "5 parcels (P103, P109, P101, P110, P105), packing exactly 44 kg out of 45 kg and achieving an optimal priority score of 335."
    )

    doc.add_heading("4. Phase 3: Shortest Road Paths & Delivery Tour", level=1)
    doc.add_paragraph(
        "After identifying which customers to visit (Sector 14, Udyog Vihar, Cyber Hub, and Ambience Mall), the system models the city road network "
        "as a weighted graph. Physical road lengths are always non-negative, so I implemented Dijkstra's algorithm with a Python heapq min-heap. "
        "This computes the true shortest road path between the Central Depot and all delivery locations in O((V + E) log V) time."
    )
    doc.add_paragraph(
        "To decide the delivery sequence, finding the mathematically optimal tour is the Traveling Salesperson Problem (TSP), which is NP-Hard (O(2^K * K^2)). "
        "In a real dispatch environment where drivers must leave quickly, exact computation is impractical. "
        "I implemented the Greedy Nearest-Neighbor heuristic: starting at Central Depot, the van always drives to the nearest unvisited customer, "
        "and returns to the depot once all deliveries are complete. For our test run, this generated a clean 34 km tour:\n"
        "Central Depot -> Sector 14 (5 km) -> Udyog Vihar (11 km) -> Cyber Hub (3 km) -> Ambience Mall (4 km) -> Central Depot (11 km)."
    )

    doc.add_heading("5. Phase 4: Performance Testing & Scalability", level=1)
    doc.add_paragraph(
        "To test how the system performs under heavy load, I wrote a benchmarking script that generates synthetic datasets ranging from N = 10 parcels "
        "up to N = 1200 parcels with expanding city maps. Each step was timed using Python's high-resolution timer (time.perf_counter())."
    )

    bench_data = [
        ["Parcels (N)", "Merge Sort (s)", "0/1 Knapsack (s)", "Dijkstra (s)", "TSP Heuristic (s)"],
        ["10", "0.00004", "0.00013", "0.00009", "0.00003"],
        ["50", "0.00014", "0.00197", "0.00005", "0.00001"],
        ["100", "0.00019", "0.00849", "0.00018", "0.00002"],
        ["200", "0.00042", "0.03140", "0.00100", "0.00005"],
        ["400", "0.00107", "0.19116", "0.00702", "0.00014"],
        ["800", "0.00211", "0.60867", "0.04586", "0.00047"],
        ["1200", "0.00347", "1.33174", "0.12011", "0.00156"]
    ]

    table = doc.add_table(rows=len(bench_data), cols=5)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(bench_data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            if r_idx == 0:
                for p in cell.paragraphs:
                    for run in p.runs:
                        run.font.bold = True
                        run.font.size = Pt(10)
            else:
                for p in cell.paragraphs:
                    for run in p.runs:
                        run.font.size = Pt(9.5)

    doc.add_paragraph("\n")
    if os.path.exists("runtime_analysis.png"):
        doc.add_picture("runtime_analysis.png", width=Inches(5.8))
        doc.add_paragraph("Figure 2: Execution Time vs Input Dataset Size (N)").alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("6. Final Output: Packing Manifest & Delivery Route Flowchart", level=1)
    doc.add_paragraph(
        "The ultimate operational output of the system consists of the optimal truck loading manifest and the driver dispatch route."
    )
    doc.add_paragraph(
        "A. Selected Cargo Manifest:\n"
        "• Parcel P103: Drop at Sector 14 (Weight: 8 kg, Priority: 60, Deadline: 1 hr)\n"
        "• Parcel P109: Drop at Udyog Vihar (Weight: 5 kg, Priority: 40, Deadline: 1 hr)\n"
        "• Parcel P101: Drop at Cyber Hub (Weight: 12 kg, Priority: 85, Deadline: 2 hr)\n"
        "• Parcel P110: Drop at Cyber Hub (Weight: 9 kg, Priority: 80, Deadline: 2 hr)\n"
        "• Parcel P105: Drop at Ambience Mall (Weight: 10 kg, Priority: 70, Deadline: 2 hr)\n"
        "Total Packed Weight: 44 kg / 45 kg (97.7% Capacity Utilization)\n"
        "Total Priority Value Achieved: 335 (Global Optimum)"
    )

    if os.path.exists("delivery_route_flowchart.png"):
        doc.add_picture("delivery_route_flowchart.png", width=Inches(6.4))
        doc.add_paragraph("Figure 3: Turn-by-Turn Delivery Route Flowchart (Total Distance: 34 km)").alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph(
        "B. Turn-by-Turn Route Execution:\n"
        "1. Depart Central Depot -> Drive 5 km -> Deliver P103 at Sector 14\n"
        "2. Depart Sector 14 -> Drive 11 km -> Deliver P109 at Udyog Vihar\n"
        "3. Depart Udyog Vihar -> Drive 3 km -> Deliver P101 & P110 at Cyber Hub\n"
        "4. Depart Cyber Hub -> Drive 4 km -> Deliver P105 at Ambience Mall\n"
        "5. Depart Ambience Mall -> Drive 11 km -> Return to Central Depot\n"
        "Total Circuit Distance Traveled: 34.0 km (Zero Backtracking)"
    )

    doc.add_heading("7. Conclusion & Practical Learnings", level=1)
    doc.add_paragraph(
        "Working on this capstone assignment helped bridge theoretical algorithmic concepts with an actual software solution. "
        "Rather than viewing Merge Sort, Knapsack, Dijkstra, and TSP as isolated exam topics, this project demonstrated how "
        "multiple algorithmic paradigms—Divide & Conquer, Dynamic Programming, Greedy Search, and Approximation—can be chained together "
        "to solve complex real-world logistical challenges."
    )

    doc.save("Mini_Courier_Planner_Final_Report.docx")
    try:
        doc.save("Mini_Courier_Planner_Report.docx")
    except PermissionError:
        pass
    print("Full report with all flowcharts and final output generated: Mini_Courier_Planner_Final_Report.docx")

if __name__ == "__main__":
    create_complete_report()

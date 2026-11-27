import os
import json
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from planner import (
    merge_sort_with_trace,
    knapsack_01_with_trace,
    dijkstra_with_trace,
    solve_tsp_with_trace,
    get_distance_matrix
)

app = Flask(__name__, static_folder="../Frontend", static_url_path="")
CORS(app)

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_data.json")
if not os.path.exists(DATA_PATH):
    DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sample_data.json")

def load_default_data():
    with open(DATA_PATH, "r") as f:
        return json.load(f)

@app.route("/")
def index():
    return send_from_directory("../Frontend", "index.html")

@app.route("/api/data", methods=["GET"])
def get_data():
    return jsonify(load_default_data())

@app.route("/api/plan", methods=["POST"])
def calculate_plan():
    payload = request.get_json() or {}
    default_data = load_default_data()

    parcels = payload.get("parcels", default_data["parcels"])
    capacity = int(payload.get("vehicle_capacity_kg", default_data["vehicle_capacity_kg"]))
    depot = payload.get("depot", default_data["depot"])
    graph = payload.get("city_graph", default_data["city_graph"])

    sorted_parcels, sort_steps = merge_sort_with_trace(parcels)

    best_value, packed_parcels, knapsack_steps = knapsack_01_with_trace(sorted_parcels, capacity)
    packed_ids = set(p["id"] for p in packed_parcels)
    unpacked_parcels = [p for p in sorted_parcels if p["id"] not in packed_ids]
    total_packed_weight = sum(p["weight"] for p in packed_parcels)

    unique_stops = list(set([p["destination"] for p in packed_parcels]))
    all_stops = [depot] + unique_stops

    dist_matrix = get_distance_matrix(graph, all_stops)

    dijkstra_steps = {}
    for stop in all_stops:
        _, steps = dijkstra_with_trace(graph, stop)
        dijkstra_steps[stop] = steps

    tour, total_distance, tsp_steps = solve_tsp_with_trace(dist_matrix, depot, unique_stops)

    legs = []
    for i in range(len(tour) - 1):
        src = tour[i]
        dst = tour[i + 1]
        dist = dist_matrix[src][dst]
        parcels_delivered = [p for p in packed_parcels if p["destination"] == dst]
        legs.append({
            "leg_number": i + 1,
            "from_stop": src,
            "to_stop": dst,
            "distance_km": dist,
            "delivered_parcels": parcels_delivered
        })

    return jsonify({
        "status": "success",
        "depot": depot,
        "capacity_kg": capacity,
        "total_incoming_parcels": len(parcels),
        "total_packed_weight": total_packed_weight,
        "capacity_utilization_pct": round((total_packed_weight / capacity) * 100, 1) if capacity > 0 else 0,
        "total_priority_score": best_value,
        "total_distance_km": total_distance,
        "sorted_parcels": sorted_parcels,
        "packed_parcels": packed_parcels,
        "unpacked_parcels": unpacked_parcels,
        "tour": tour,
        "legs": legs,
        "distance_matrix": dist_matrix,
        "sort_steps": sort_steps,
        "knapsack_steps": knapsack_steps,
        "dijkstra_steps": dijkstra_steps,
        "tsp_steps": tsp_steps
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

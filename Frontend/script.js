const DEFAULT_DATA = {
  depot: "Central Depot",
  vehicle_capacity_kg: 45,
  city_graph: {
    "Central Depot": [["Cyber Hub", 8], ["Sector 14", 5], ["Udyog Vihar", 6]],
    "Cyber Hub": [["Central Depot", 8], ["Udyog Vihar", 3], ["DLF Phase 1", 7], ["Ambience Mall", 4]],
    "Sector 14": [["Central Depot", 5], ["MG Road", 6], ["South City", 9]],
    "Udyog Vihar": [["Central Depot", 6], ["Cyber Hub", 3], ["Ambience Mall", 5], ["MG Road", 7]],
    "DLF Phase 1": [["Cyber Hub", 7], ["Golf Course Road", 5], ["MG Road", 4]],
    "Ambience Mall": [["Cyber Hub", 4], ["Udyog Vihar", 5], ["DLF Phase 1", 6]],
    "MG Road": [["Sector 14", 6], ["Udyog Vihar", 7], ["DLF Phase 1", 4], ["South City", 5], ["Golf Course Road", 8]],
    "South City": [["Sector 14", 9], ["MG Road", 5], ["Sohna Road", 7]],
    "Golf Course Road": [["DLF Phase 1", 5], ["MG Road", 8], ["Sohna Road", 10]],
    "Sohna Road": [["South City", 7], ["Golf Course Road", 10]]
  },
  parcels: [
    {"id": "P101", "destination": "Cyber Hub", "weight": 12, "priority": 85, "deadline_hr": 2},
    {"id": "P102", "destination": "Sohna Road", "weight": 18, "priority": 90, "deadline_hr": 5},
    {"id": "P103", "destination": "Sector 14", "weight": 8, "priority": 60, "deadline_hr": 1},
    {"id": "P104", "destination": "DLF Phase 1", "weight": 15, "priority": 75, "deadline_hr": 3},
    {"id": "P105", "destination": "Ambience Mall", "weight": 10, "priority": 70, "deadline_hr": 2},
    {"id": "P106", "destination": "South City", "weight": 14, "priority": 65, "deadline_hr": 4},
    {"id": "P107", "destination": "MG Road", "weight": 7, "priority": 50, "deadline_hr": 3},
    {"id": "P108", "destination": "Golf Course Road", "weight": 20, "priority": 95, "deadline_hr": 6},
    {"id": "P109", "destination": "Udyog Vihar", "weight": 5, "priority": 40, "deadline_hr": 1},
    {"id": "P110", "destination": "Cyber Hub", "weight": 9, "priority": 80, "deadline_hr": 2}
  ]
};

let activeParcels = JSON.parse(JSON.stringify(DEFAULT_DATA.parcels));
let activeGraph = JSON.parse(JSON.stringify(DEFAULT_DATA.city_graph));
let activeDepot = DEFAULT_DATA.depot;
let isBackendConnected = false;
let currentPlanResult = null;

const API_BASE = "http://127.0.0.1:5000";

async function checkBackendConnection() {
  const pill = document.getElementById("connection-pill");
  const dot = document.getElementById("status-dot");
  const txt = document.getElementById("status-text");

  try {
    const res = await fetch(`${API_BASE}/api/data`, { method: "GET" });
    if (res.ok) {
      isBackendConnected = true;
      dot.className = "status-dot connected";
      txt.textContent = "Backend: Connected (Flask 5000)";
      pill.style.borderColor = "var(--accent-success)";
      return true;
    }
  } catch (err) {
    isBackendConnected = false;
    dot.className = "status-dot";
    txt.textContent = "Backend: Standalone Client Mode";
    pill.style.borderColor = "var(--border-color)";
    return false;
  }
}

function clientMergeSort(arr) {
  if (arr.length <= 1) return arr;
  const mid = Math.floor(arr.length / 2);
  const left = clientMergeSort(arr.slice(0, mid));
  const right = clientMergeSort(arr.slice(mid));
  const merged = [];
  let i = 0, j = 0;
  while (i < left.length && j < right.length) {
    const a = left[i], b = right[j];
    let before = false;
    if (a.deadline_hr !== b.deadline_hr) {
      before = a.deadline_hr < b.deadline_hr;
    } else {
      before = a.priority > b.priority;
    }
    if (before) {
      merged.push(left[i++]);
    } else {
      merged.push(right[j++]);
    }
  }
  return merged.concat(left.slice(i)).concat(right.slice(j));
}

function clientKnapsack01(parcels, capacity) {
  const n = parcels.length;
  const dp = Array.from({ length: n + 1 }, () => new Array(capacity + 1).fill(0));
  for (let i = 1; i <= n; i++) {
    const wt = parcels[i - 1].weight;
    const val = parcels[i - 1].priority;
    for (let w = 0; w <= capacity; w++) {
      if (wt <= w) {
        dp[i][w] = Math.max(dp[i - 1][w], val + dp[i - 1][w - wt]);
      } else {
        dp[i][w] = dp[i - 1][w];
      }
    }
  }
  const chosen = [];
  let wRem = capacity;
  for (let i = n; i > 0; i--) {
    if (dp[i][wRem] !== dp[i - 1][wRem]) {
      chosen.push(parcels[i - 1]);
      wRem -= parcels[i - 1].weight;
    }
  }
  chosen.reverse();
  return { maxValue: dp[n][capacity], chosenParcels: chosen };
}

function clientDijkstra(graph, start) {
  const dist = {};
  for (const node in graph) dist[node] = Infinity;
  dist[start] = 0;
  const unvisited = new Set(Object.keys(graph));

  while (unvisited.size > 0) {
    let curr = null;
    let minD = Infinity;
    for (const node of unvisited) {
      if (dist[node] < minD) {
        minD = dist[node];
        curr = node;
      }
    }
    if (curr === null || minD === Infinity) break;
    unvisited.delete(curr);

    const neighbors = graph[curr] || [];
    for (const [nbr, weight] of neighbors) {
      if (dist[curr] + weight < dist[nbr]) {
        dist[nbr] = dist[curr] + weight;
      }
    }
  }
  return dist;
}

function clientNearestNeighborTSP(distMatrix, depot, customers) {
  const unvisited = new Set(customers.filter(c => c !== depot));
  const route = [depot];
  let curr = depot;
  let totalKm = 0;
  while (unvisited.size > 0) {
    let bestNext = null;
    let bestDist = Infinity;
    for (const node of unvisited) {
      const d = distMatrix[curr][node];
      if (d < bestDist) {
        bestDist = d;
        bestNext = node;
      }
    }
    totalKm += bestDist;
    route.push(bestNext);
    unvisited.delete(bestNext);
    curr = bestNext;
  }
  totalKm += distMatrix[curr][depot];
  route.push(depot);
  return { tour: route, totalDistance: totalKm };
}

function calculatePlanLocally(parcels, capacity, depot, graph) {
  const sorted = clientMergeSort(parcels);
  const { maxValue, chosenParcels } = clientKnapsack01(sorted, capacity);
  const packedIds = new Set(chosenParcels.map(p => p.id));
  const unpacked = sorted.filter(p => !packedIds.has(p.id));
  const totalWeight = chosenParcels.reduce((sum, p) => sum + p.weight, 0);

  const uniqueStops = Array.from(new Set(chosenParcels.map(p => p.destination)));
  const allStops = [depot, ...uniqueStops];
  const distMatrix = {};
  for (const s of allStops) {
    distMatrix[s] = clientDijkstra(graph, s);
  }
  const { tour, totalDistance } = clientNearestNeighborTSP(distMatrix, depot, uniqueStops);

  const legs = [];
  for (let i = 0; i < tour.length - 1; i++) {
    const src = tour[i];
    const dst = tour[i + 1];
    const dist = distMatrix[src][dst];
    const delivered = chosenParcels.filter(p => p.destination === dst);
    legs.push({
      leg_number: i + 1,
      from_stop: src,
      to_stop: dst,
      distance_km: dist,
      delivered_parcels: delivered
    });
  }

  return {
    status: "success",
    depot,
    capacity_kg: capacity,
    total_incoming_parcels: parcels.length,
    total_packed_weight: totalWeight,
    capacity_utilization_pct: capacity > 0 ? ((totalWeight / capacity) * 100).toFixed(1) : 0,
    total_priority_score: maxValue,
    total_distance_km: totalDistance,
    sorted_parcels: sorted,
    packed_parcels: chosenParcels,
    unpacked_parcels: unpacked,
    tour,
    legs,
    distance_matrix: distMatrix
  };
}

async function executeOptimization(lastAddedId = null) {
  const capacity = parseInt(document.getElementById("van-capacity-input").value, 10);
  const feedback = document.getElementById("plan-feedback");
  const spinner = document.getElementById("btn-spinner");
  const btnText = document.getElementById("btn-text");

  if (isNaN(capacity) || capacity < 5) {
    feedback.className = "form-feedback error";
    feedback.textContent = "Please enter a valid truck capacity of at least 5 kg.";
    return;
  }

  spinner.style.display = "inline-block";
  btnText.textContent = "Optimizing...";
  feedback.className = "form-feedback";
  feedback.textContent = "";

  try {
    let result = null;
    if (isBackendConnected) {
      try {
        const response = await fetch(`${API_BASE}/api/plan`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            parcels: activeParcels,
            vehicle_capacity_kg: capacity,
            depot: activeDepot,
            city_graph: activeGraph
          })
        });
        if (response.ok) {
          result = await response.json();
        }
      } catch (e) {
        result = null;
      }
    }

    if (!result) {
      result = calculatePlanLocally(activeParcels, capacity, activeDepot, activeGraph);
    }

    currentPlanResult = result;
    renderResults(result);

    const capacityBox = document.getElementById("kpi-capacity").parentElement;
    capacityBox.classList.remove("highlight-pulse");
    void capacityBox.offsetWidth;
    capacityBox.classList.add("highlight-pulse");

    feedback.className = "form-feedback success highlight-pulse";
    if (lastAddedId) {
      const isLoaded = result.packed_parcels.some(p => p.id === lastAddedId);
      if (isLoaded) {
        feedback.textContent = `Optimization Updated in Real Time: Parcel ${lastAddedId} LOADED! Van: ${result.total_packed_weight}/${capacity} kg (${result.capacity_utilization_pct}%), Route: ${result.total_distance_km} km.`;
      } else {
        feedback.textContent = `Optimization Updated in Real Time: Parcel ${lastAddedId} added to pool but DEFERRED (Van full at ${result.total_packed_weight}/${capacity} kg). Increase van capacity to pack it!`;
      }
    } else {
      feedback.textContent = `Optimization Complete: Packed ${result.packed_parcels.length} parcels (${result.total_packed_weight}/${capacity} kg), Route: ${result.total_distance_km} km.`;
    }
  } catch (err) {
    feedback.className = "form-feedback error";
    feedback.textContent = `Error executing optimization: ${err.message}`;
  } finally {
    spinner.style.display = "none";
    btnText.textContent = "Execute Optimization";
  }
}

const NODE_POSITIONS = {
  "Central Depot":   { x: 400, y: 190 },
  "Sector 14":       { x: 230, y: 130 },
  "Cyber Hub":       { x: 530, y: 110 },
  "Udyog Vihar":     { x: 410, y: 110 },
  "Ambience Mall":   { x: 580, y: 170 },
  "DLF Phase 1":     { x: 620, y: 240 },
  "MG Road":         { x: 310, y: 250 },
  "South City":      { x: 200, y: 300 },
  "Golf Course Road":{ x: 680, y: 310 },
  "Sohna Road":      { x: 350, y: 310 }
};

function renderResults(result) {
  document.getElementById("kpi-capacity").textContent = `${result.total_packed_weight} / ${result.capacity_kg} kg`;
  document.getElementById("kpi-pct").textContent = `${result.capacity_utilization_pct}% Packed`;
  document.getElementById("kpi-priority").textContent = result.total_priority_score;
  document.getElementById("kpi-distance").textContent = `${result.total_distance_km} km`;

  const packedCount = result.packed_parcels.length;
  const totalCount  = result.total_incoming_parcels;
  document.getElementById("kpi-parcels").textContent = `${packedCount} / ${totalCount}`;

  const now = new Date();
  const currentHour = now.getHours();
  const missedCount = result.packed_parcels.filter(p => p.deadline_hr <= currentHour && p.deadline_hr > 0).length;
  const deadlineLabel = document.getElementById("kpi-deadline-label");
  if (missedCount === 0) {
    deadlineLabel.textContent = "Zero Deadline Misses";
    deadlineLabel.style.color = "var(--accent-success)";
  } else {
    deadlineLabel.textContent = `${missedCount} Deadline Miss${missedCount > 1 ? "es" : ""}`;
    deadlineLabel.style.color = "var(--accent-error)";
  }

  const parcelsBox = document.getElementById("kpi-parcels-box");
  parcelsBox.classList.remove("highlight-pulse");
  void parcelsBox.offsetWidth;
  parcelsBox.classList.add("highlight-pulse");

  const packedSet = new Set(result.packed_parcels.map(p => p.id));
  const tbody = document.getElementById("parcels-tbody");
  tbody.innerHTML = "";

  result.sorted_parcels.forEach(p => {
    const isPacked = packedSet.has(p.id);
    const tr = document.createElement("tr");
    tr.dataset.parcelId = p.id;
    tr.dataset.dest = p.destination.toLowerCase();
    tr.innerHTML = `
      <td><strong>${p.id}</strong></td>
      <td>${p.destination}</td>
      <td>${p.weight} kg</td>
      <td>${p.priority}</td>
      <td>${p.deadline_hr} hr</td>
      <td><span class="status-badge ${isPacked ? 'loaded' : 'deferred'}">${isPacked ? 'LOADED' : 'DEFERRED'}</span></td>
    `;
    tbody.appendChild(tr);
  });
  document.getElementById("parcel-count-summary").textContent = `${result.sorted_parcels.length} Parcels Evaluated`;

  const tourContainer = document.getElementById("tour-container");
  tourContainer.innerHTML = "";

  result.legs.forEach(leg => {
    const stepDiv = document.createElement("div");
    stepDiv.className = "timeline-step";
    const parcelText = leg.delivered_parcels.length > 0 
      ? `Drop: ${leg.delivered_parcels.map(p => `${p.id} (${p.weight}kg, Pri: ${p.priority})`).join(", ")}`
      : "Return to Central Hub";

    stepDiv.innerHTML = `
      <div class="step-circle">${leg.leg_number}</div>
      <div class="step-details">
        <div class="step-title">${leg.from_stop} &rarr; ${leg.to_stop} (${leg.distance_km} km)</div>
        <div class="step-meta">${parcelText}</div>
      </div>
    `;
    tourContainer.appendChild(stepDiv);
  });

  renderRouteGraph(result);
  renderTraceSteps(result);
}

function renderRouteGraph(result) {
  const canvas = document.getElementById("route-graph");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const W = canvas.width;
  const H = canvas.height;
  ctx.clearRect(0, 0, W, H);

  const isDark = document.documentElement.getAttribute("data-theme") === "dark";
  const edgeColor      = isDark ? "#334155" : "#cbd5e1";
  const edgeLabelColor = isDark ? "#64748b" : "#94a3b8";
  const textColor      = isDark ? "#f8fafc" : "#0f172a";
  const depotColor     = "#22c55e";
  const stopColor      = "#3b82f6";
  const idleColor      = isDark ? "#334155" : "#e2e8f0";
  const idleText       = isDark ? "#64748b" : "#94a3b8";
  const routeColor     = "#f97316";

  const graph = result.distance_matrix || {};
  const tour  = result.tour || [];
  const depot = result.depot || "Central Depot";
  const deliveryStops = new Set((result.packed_parcels || []).map(p => p.destination));

  const nodes = Object.keys(NODE_POSITIONS);

  ctx.font = "11px Inter, sans-serif";
  ctx.lineWidth = 1;

  const drawnEdges = new Set();
  for (const src of nodes) {
    const neighbors = (activeGraph[src] || []);
    for (const [dst, km] of neighbors) {
      const key = [src, dst].sort().join("||");
      if (drawnEdges.has(key)) continue;
      drawnEdges.add(key);
      const sp = NODE_POSITIONS[src];
      const dp = NODE_POSITIONS[dst];
      if (!sp || !dp) continue;
      ctx.beginPath();
      ctx.moveTo(sp.x, sp.y);
      ctx.lineTo(dp.x, dp.y);
      ctx.strokeStyle = edgeColor;
      ctx.lineWidth = 1;
      ctx.stroke();
      const mx = (sp.x + dp.x) / 2;
      const my = (sp.y + dp.y) / 2;
      ctx.fillStyle = edgeLabelColor;
      ctx.font = "9px Inter, sans-serif";
      ctx.fillText(`${km}km`, mx + 2, my - 2);
    }
  }

  for (let i = 0; i < tour.length - 1; i++) {
    const src = tour[i];
    const dst = tour[i + 1];
    const sp = NODE_POSITIONS[src];
    const dp = NODE_POSITIONS[dst];
    if (!sp || !dp) continue;
    ctx.beginPath();
    ctx.moveTo(sp.x, sp.y);
    ctx.lineTo(dp.x, dp.y);
    ctx.strokeStyle = routeColor;
    ctx.lineWidth = 2.5;
    ctx.stroke();

    const angle = Math.atan2(dp.y - sp.y, dp.x - sp.x);
    const mx = (sp.x + dp.x) / 2;
    const my = (sp.y + dp.y) / 2;
    const al = 8;
    ctx.beginPath();
    ctx.moveTo(mx, my);
    ctx.lineTo(mx - al * Math.cos(angle - 0.4), my - al * Math.sin(angle - 0.4));
    ctx.lineTo(mx - al * Math.cos(angle + 0.4), my - al * Math.sin(angle + 0.4));
    ctx.closePath();
    ctx.fillStyle = routeColor;
    ctx.fill();
  }

  for (const name of nodes) {
    const pos = NODE_POSITIONS[name];
    if (!pos) continue;
    const isDepot = name === depot;
    const isStop  = deliveryStops.has(name);
    const r = isDepot ? 14 : 10;
    const fillC = isDepot ? depotColor : (isStop ? stopColor : idleColor);
    const textC = isDepot || isStop ? "#ffffff" : idleText;

    ctx.beginPath();
    ctx.arc(pos.x, pos.y, r, 0, Math.PI * 2);
    ctx.fillStyle = fillC;
    ctx.fill();
    ctx.strokeStyle = isDark ? "#1e293b" : "#ffffff";
    ctx.lineWidth = 2;
    ctx.stroke();

    const short = name.split(" ").map(w => w[0]).join("").substring(0, 3);
    ctx.fillStyle = textC;
    ctx.font = `bold ${isDepot ? 10 : 9}px Inter, sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(short, pos.x, pos.y);

    ctx.fillStyle = textColor;
    ctx.font = "10px Inter, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "top";
    ctx.fillText(name, pos.x, pos.y + r + 3);
  }
  ctx.textAlign = "left";
  ctx.textBaseline = "alphabetic";
}

function clientMergeSortWithTrace(arr) {
  const steps = [];
  function sortRec(sub) {
    if (sub.length <= 1) return sub;
    const mid = Math.floor(sub.length / 2);
    const leftIds  = sub.slice(0, mid).map(p => p.id);
    const rightIds = sub.slice(mid).map(p => p.id);
    steps.push({ phase: "Divide", detail: `Split [${sub.map(p => p.id).join(", ")}] into Left ${JSON.stringify(leftIds)} and Right ${JSON.stringify(rightIds)}` });
    const left  = sortRec(sub.slice(0, mid));
    const right = sortRec(sub.slice(mid));
    const merged = [];
    let i = 0, j = 0;
    while (i < left.length && j < right.length) {
      const a = left[i], b = right[j];
      let before = a.deadline_hr !== b.deadline_hr ? a.deadline_hr < b.deadline_hr : a.priority > b.priority;
      if (before) merged.push(left[i++]); else merged.push(right[j++]);
    }
    while (i < left.length)  merged.push(left[i++]);
    while (j < right.length) merged.push(right[j++]);
    steps.push({ phase: "Merge", detail: `Merged -> [${merged.map(p => `${p.id}(${p.deadline_hr}h/${p.priority})`).join(", ")}]` });
    return merged;
  }
  const sorted = sortRec(arr);
  return { sorted, steps };
}

function clientKnapsackWithTrace(parcels, capacity) {
  const n = parcels.length;
  const dp = Array.from({ length: n + 1 }, () => new Array(capacity + 1).fill(0));
  const steps = [{ phase: "DP Init", detail: `Initialized DP table (${n + 1} rows x ${capacity + 1} cols) for ${n} parcels, ${capacity} kg capacity.` }];
  for (let i = 1; i <= n; i++) {
    const p = parcels[i - 1];
    const wt = p.weight, val = p.priority;
    for (let w = 0; w <= capacity; w++) {
      dp[i][w] = wt <= w ? Math.max(dp[i-1][w], val + dp[i-1][w-wt]) : dp[i-1][w];
    }
    steps.push({ phase: "DP Row", detail: `Evaluated ${p.id} (wt=${wt}kg, val=${val}): best at full cap ${capacity}kg = ${dp[i][capacity]}.` });
  }
  const chosen = [];
  let wRem = capacity;
  for (let i = n; i > 0; i--) {
    const p = parcels[i - 1];
    if (dp[i][wRem] !== dp[i-1][wRem]) {
      chosen.push(p);
      steps.push({ phase: "Backtrack", detail: `dp[${i}][${wRem}]=${dp[i][wRem]} != dp[${i-1}][${wRem}]=${dp[i-1][wRem]} -> INCLUDE ${p.id} (${p.weight}kg). Remaining: ${wRem - p.weight}kg.` });
      wRem -= p.weight;
    } else {
      steps.push({ phase: "Backtrack", detail: `dp[${i}][${wRem}]==${dp[i][wRem]} -> SKIP ${p.id} (${p.weight}kg).` });
    }
  }
  chosen.reverse();
  return { maxValue: dp[n][capacity], chosenParcels: chosen, steps };
}

function clientDijkstraWithTrace(graph, start) {
  const dist = {};
  for (const node in graph) dist[node] = Infinity;
  dist[start] = 0;
  const unvisited = new Set(Object.keys(graph));
  const steps = [{ phase: "Init", detail: `Source = ${start} (dist=0), all other ${Object.keys(graph).length - 1} nodes set to Infinity.` }];
  while (unvisited.size > 0) {
    let curr = null, minD = Infinity;
    for (const node of unvisited) { if (dist[node] < minD) { minD = dist[node]; curr = node; } }
    if (curr === null || minD === Infinity) break;
    unvisited.delete(curr);
    const relaxed = [];
    for (const [nbr, weight] of (graph[curr] || [])) {
      if (dist[curr] + weight < dist[nbr]) {
        const old = dist[nbr] === Infinity ? "inf" : `${dist[nbr]}km`;
        dist[nbr] = dist[curr] + weight;
        relaxed.push(`${nbr}: ${old} -> ${dist[nbr]}km`);
      }
    }
    if (relaxed.length) steps.push({ phase: "Relax", detail: `Popped ${curr} (${minD}km) -> Updated ${relaxed.join(", ")}` });
  }
  return { dist, steps };
}

function clientTSPWithTrace(distMatrix, depot, customers) {
  const unvisited = new Set(customers.filter(c => c !== depot));
  const route = [depot];
  let curr = depot, totalKm = 0, stepNum = 1;
  const steps = [];
  while (unvisited.size > 0) {
    const candidates = Array.from(unvisited).map(c => `${c} (${distMatrix[curr][c]}km)`).join(", ");
    let bestNext = null, bestDist = Infinity;
    for (const node of unvisited) {
      const d = distMatrix[curr][node];
      if (d < bestDist) { bestDist = d; bestNext = node; }
    }
    totalKm += bestDist;
    steps.push({ phase: `Hop ${stepNum}`, detail: `At ${curr}: evaluated [${candidates}] -> Picked nearest: ${bestNext} (+${bestDist}km, cumulative: ${totalKm}km).` });
    route.push(bestNext);
    unvisited.delete(bestNext);
    curr = bestNext;
    stepNum++;
  }
  const retDist = distMatrix[curr][depot];
  totalKm += retDist;
  route.push(depot);
  steps.push({ phase: `Hop ${stepNum}`, detail: `All stops visited. Returning ${curr} -> ${depot} (+${retDist}km). Final circuit: ${totalKm}km.` });
  return { tour: route, totalDistance: totalKm, steps };
}

function getTraceBadgeClass(phase) {
  const p = phase.toLowerCase();
  if (p === "divide")          return "badge-divide";
  if (p === "merge")           return "badge-merge";
  if (p === "dp init")         return "badge-dp-init";
  if (p === "dp row")          return "badge-dp-row";
  if (p === "backtrack")       return "badge-backtrack";
  if (p === "init")            return "badge-init";
  if (p === "relax")           return "badge-relax";
  if (p.startsWith("hop"))     return "badge-hop";
  return "badge-init";
}

function buildStepItems(steps) {
  if (!steps || steps.length === 0) return `<div class="trace-empty">No steps recorded.</div>`;
  return steps.map(s => `
    <div class="trace-step-item">
      <span class="trace-step-badge ${getTraceBadgeClass(s.phase)}">${s.phase}</span>
      <span class="trace-step-detail">${s.detail}</span>
    </div>
  `).join("");
}

function renderTraceSteps(result) {
  const sortSteps  = result.sort_steps      || [];
  const knapSteps  = result.knapsack_steps  || [];
  const dijkAll    = result.dijkstra_steps  || {};
  const tspSteps   = result.tsp_steps       || [];

  const toClientSort = sortSteps.length === 0;
  let finalSortSteps = sortSteps;
  if (toClientSort) {
    const r = clientMergeSortWithTrace(result.sorted_parcels || []);
    finalSortSteps = r.steps;
  }
  let finalKnapSteps = knapSteps;
  if (finalKnapSteps.length === 0) {
    const r = clientKnapsackWithTrace(result.sorted_parcels || [], result.capacity_kg || 45);
    finalKnapSteps = r.steps;
  }
  let finalDijkAll = dijkAll;
  if (Object.keys(finalDijkAll).length === 0) {
    for (const stop of [result.depot, ...(result.packed_parcels || []).map(p => p.destination)]) {
      if (stop && !finalDijkAll[stop]) {
        const r = clientDijkstraWithTrace(activeGraph, stop);
        finalDijkAll[stop] = r.steps;
      }
    }
  }
  let finalTspSteps = tspSteps;
  if (finalTspSteps.length === 0) {
    const uniqueStops = [...new Set((result.packed_parcels || []).map(p => p.destination))];
    const r = clientTSPWithTrace(result.distance_matrix || {}, result.depot, uniqueStops);
    finalTspSteps = r.steps;
  }

  document.getElementById("sort-steps-list").innerHTML = buildStepItems(finalSortSteps);
  document.getElementById("knap-steps-list").innerHTML = buildStepItems(finalKnapSteps);
  document.getElementById("tsp-steps-list").innerHTML  = buildStepItems(finalTspSteps);

  const dijkSelect = document.getElementById("dijk-source-select");
  const sources = Object.keys(finalDijkAll);
  dijkSelect.innerHTML = sources.map(s => `<option value="${s}">${s}</option>`).join("");

  function renderDijkForSource(src) {
    document.getElementById("dijk-steps-list").innerHTML = buildStepItems(finalDijkAll[src] || []);
  }
  renderDijkForSource(sources[0] || "");
  dijkSelect.onchange = () => renderDijkForSource(dijkSelect.value);
}

function setupEventListeners() {
  // 1. Dark Mode Toggle
  const themeToggle = document.getElementById("theme-toggle");
  const themeText = document.getElementById("theme-text");
  const savedTheme = localStorage.getItem("preferred-theme") || "light";
  document.documentElement.setAttribute("data-theme", savedTheme);
  themeText.textContent = savedTheme === "dark" ? "Light" : "Dark";

  themeToggle.addEventListener("click", () => {
    const curr = document.documentElement.getAttribute("data-theme");
    const next = curr === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem("preferred-theme", next);
    themeText.textContent = next === "dark" ? "Light" : "Dark";
  });

  // 3. Site Search Filter
  const searchInput = document.getElementById("site-search");
  searchInput.addEventListener("input", (e) => {
    const term = e.target.value.toLowerCase().trim();
    const rows = document.querySelectorAll("#parcels-tbody tr");
    rows.forEach(r => {
      const text = r.textContent.toLowerCase();
      r.style.display = text.includes(term) ? "" : "none";
    });
    const steps = document.querySelectorAll("#tour-container .timeline-step");
    steps.forEach(s => {
      const text = s.textContent.toLowerCase();
      s.style.display = text.includes(term) ? "" : "none";
    });
  });

  // 8. Scroll Progress Bar
  window.addEventListener("scroll", () => {
    const winScroll = document.documentElement.scrollTop || document.body.scrollTop;
    const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const scrolled = (winScroll / height) * 100;
    document.getElementById("scroll-progress").style.width = `${scrolled}%`;

    // 4. Back to Top Button
    const backBtn = document.getElementById("back-to-top");
    if (winScroll > 250) {
      backBtn.style.display = "flex";
    } else {
      backBtn.style.display = "none";
    }
  });

  document.getElementById("back-to-top").addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  // 9. Copy Button
  document.getElementById("copy-route-btn").addEventListener("click", () => {
    if (!currentPlanResult) return;
    const tourText = currentPlanResult.tour.join(" -> ");
    const manifest = `MINI-COURIER DISPATCH MANIFEST\nTotal Distance: ${currentPlanResult.total_distance_km} km\nRoute: ${tourText}\nPacked Weight: ${currentPlanResult.total_packed_weight}/${currentPlanResult.capacity_kg} kg\nOptimal Score: ${currentPlanResult.total_priority_score}`;
    navigator.clipboard.writeText(manifest).then(() => {
      const btn = document.getElementById("copy-route-btn");
      const orig = btn.textContent;
      btn.textContent = "Copied!";
      setTimeout(() => btn.textContent = orig, 1800);
    });
  });

  // 10. Print Button
  document.getElementById("print-sheet-btn").addEventListener("click", () => {
    window.print();
  });

  // 13. Password Visibility Toggle
  const togglePwBtn = document.getElementById("toggle-pw-btn");
  const pinInput = document.getElementById("dispatcher-pin");
  togglePwBtn.addEventListener("click", () => {
    if (pinInput.type === "password") {
      pinInput.type = "text";
      togglePwBtn.textContent = "Hide";
    } else {
      pinInput.type = "password";
      togglePwBtn.textContent = "Show";
    }
  });

  // 14. UTM Tracking
  const urlParams = new URLSearchParams(window.location.search);
  if (urlParams.has("utm_source") || urlParams.has("utm_medium") || urlParams.has("utm_campaign")) {
    const utmBar = document.getElementById("utm-bar");
    utmBar.style.display = "block";
    document.getElementById("utm-source").textContent = urlParams.get("utm_source") || "direct";
    document.getElementById("utm-medium").textContent = urlParams.get("utm_medium") || "none";
    document.getElementById("utm-campaign").textContent = urlParams.get("utm_campaign") || "academic";
  }

  // 17. Confirmation Modal (Reset Action)
  const modal = document.getElementById("confirm-modal");
  document.getElementById("reset-modal-btn").addEventListener("click", () => {
    modal.style.display = "flex";
  });
  document.getElementById("modal-cancel-btn").addEventListener("click", () => {
    modal.style.display = "none";
  });
  document.getElementById("modal-confirm-btn").addEventListener("click", () => {
    activeParcels = JSON.parse(JSON.stringify(DEFAULT_DATA.parcels));
    document.getElementById("van-capacity-input").value = 45;
    modal.style.display = "none";
    executeOptimization();
  });

  // 2. Cookie Banner
  const cookieBanner = document.getElementById("cookie-banner");
  if (localStorage.getItem("cookie-acknowledged") === "true") {
    cookieBanner.style.display = "none";
  }
  document.getElementById("cookie-accept-btn").addEventListener("click", () => {
    localStorage.setItem("cookie-acknowledged", "true");
    cookieBanner.style.display = "none";
  });

  // 19. Expandable FAQ Accordion
  document.querySelectorAll(".faq-header").forEach(header => {
    header.addEventListener("click", () => {
      const body = header.nextElementSibling;
      const isOpen = body.classList.contains("open");
      document.querySelectorAll(".faq-body").forEach(b => b.classList.remove("open"));
      document.querySelectorAll(".faq-header span:last-child").forEach(s => s.textContent = "+");
      if (!isOpen) {
        body.classList.add("open");
        header.querySelector("span:last-child").textContent = "−";
      }
    });
  });

  // Trace Tabs
  document.querySelectorAll(".trace-tab").forEach(tab => {
    tab.addEventListener("click", () => {
      document.querySelectorAll(".trace-tab").forEach(t => t.classList.remove("active"));
      document.querySelectorAll(".trace-panel").forEach(p => p.classList.remove("active"));
      tab.classList.add("active");
      document.getElementById(tab.dataset.tab).classList.add("active");
    });
  });

  // Redraw route graph on theme change
  document.getElementById("theme-toggle").addEventListener("click", () => {
    if (currentPlanResult) renderRouteGraph(currentPlanResult);
  });

  // 20. Floating Contact Button
  document.getElementById("floating-contact").addEventListener("click", () => {
    alert("Mini-Courier Dispatch System\nLogistics & Algorithmic Route Optimization Console\nStatus: Operational");
  });

  // Add Parcel Form
  document.getElementById("add-parcel-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const id = document.getElementById("new-parcel-id").value.trim().toUpperCase();
    const dest = document.getElementById("new-parcel-dest").value;
    const weight = parseInt(document.getElementById("new-parcel-weight").value, 10);
    const priority = parseInt(document.getElementById("new-parcel-priority").value, 10);
    const deadline = parseInt(document.getElementById("new-parcel-deadline").value, 10);
    const feedback = document.getElementById("add-feedback");

    if (!id) {
      feedback.className = "form-feedback error";
      feedback.textContent = "Error: Parcel ID is mandatory.";
      return;
    }

    if (activeParcels.some(p => p.id === id)) {
      feedback.className = "form-feedback error";
      feedback.textContent = `Error: Parcel ${id} already exists in the manifest.`;
      return;
    }

    activeParcels.push({ id, destination: dest, weight, priority, deadline_hr: deadline });
    feedback.className = "form-feedback success";
    feedback.textContent = `Parcel ${id} added successfully.`;
    document.getElementById("new-parcel-id").value = "";
    executeOptimization(id);
  });

  // Real-time recalculation on Van Capacity adjustment
  document.getElementById("van-capacity-input").addEventListener("input", () => {
    executeOptimization();
  });

  // Optimization Trigger Button
  document.getElementById("run-plan-btn").addEventListener("click", () => executeOptimization());
}

document.addEventListener("DOMContentLoaded", async () => {
  setupEventListeners();
  await checkBackendConnection();
  executeOptimization();
});

const statusCard = document.getElementById("status-card");
const statusValue = document.getElementById("status-value");
const stateValue = document.getElementById("state-value");
const summary = document.getElementById("summary");
const lastUpdate = document.getElementById("last-update");
const activePath = document.getElementById("active-path");
const target = document.getElementById("target");
const nextHop = document.getElementById("next-hop");
const neighbors = document.getElementById("neighbors");
const checks = document.getElementById("checks");

const nodeIds = ["BASE", "HELI-ALFA", "HELI-BRAVO", "HELI-CHARLIE"];
const linkIds = ["BASE-ALFA", "ALFA-BRAVO", "BASE-CHARLIE", "CHARLIE-BRAVO"];

function statusClass(status) {
  return { GREEN: "green", YELLOW: "yellow", RED: "red", INFO: "info" }[status] || "standby";
}

function clearVisualState() {
  statusCard.className = "status-card";
  nodeIds.forEach((id) => {
    const node = document.getElementById(`node-${id}`);
    node.classList.remove("active", "degraded", "critical", "info");
  });
  linkIds.forEach((id) => {
    const link = document.getElementById(`link-${id}`);
    link.classList.remove("green", "yellow", "red", "info", "degraded");
  });
}

function renderStatus(payload) {
  const report = payload.report;
  const topology = payload.topology;
  const visualStatus = statusClass(report.status);
  clearVisualState();

  statusCard.classList.add(`status-${visualStatus}`);
  statusValue.textContent = report.status;
  stateValue.textContent = report.state;
  summary.textContent = report.summary;
  lastUpdate.textContent = new Date().toLocaleTimeString();

  activePath.textContent = report.active_path ? report.active_path.join(" → ") : "No active path";
  target.textContent = `${report.target.node} · ${report.target.loopback}`;
  nextHop.textContent = report.next_hops.length ? report.next_hops.join(", ") : "N/A";

  if (report.active_path) {
    report.active_path.forEach((id) => {
      const node = document.getElementById(`node-${id}`);
      if (node) node.classList.add(report.status === "YELLOW" ? "degraded" : visualStatus);
    });
  } else if (report.status === "RED") {
    nodeIds.forEach((id) => document.getElementById(`node-${id}`).classList.add("critical"));
  } else if (report.status === "INFO") {
    nodeIds.forEach((id) => document.getElementById(`node-${id}`).classList.add("info"));
  }

  topology.links.forEach((link) => {
    const line = document.getElementById(`link-${link.id}`);
    if (!line) return;
    const cls = {
      green: "green", yellow: "yellow", red: "red", info: "info",
      down: "red", degraded: "degraded", standby: ""
    }[link.status];
    if (cls) line.classList.add(cls);
  });

  renderNeighbors(report.ospf_neighbors);
  renderChecks(report.checks);
}

function renderNeighbors(items) {
  if (!items.length) {
    neighbors.innerHTML = `<div class="row"><div>No OSPF neighbors available<small>Adjacency information missing or down</small></div><span class="pill warn">WARN</span></div>`;
    return;
  }
  neighbors.innerHTML = items.map((n) => `
    <div class="row">
      <div><strong>${n.node}</strong><small>${n.router_id} · ${n.interface || "N/A"}</small></div>
      <span class="pill ${n.is_full ? "full" : "warn"}">${n.state}</span>
    </div>
  `).join("");
}

function renderChecks(items) {
  checks.innerHTML = items.map((c) => {
    const cls = c.result.toLowerCase();
    return `<div class="row"><div><strong>${c.name}</strong><small>${c.detail}</small></div><span class="pill ${cls}">${c.result}</span></div>`;
  }).join("");
}

async function fetchStatus() {
  const res = await fetch("/api/status");
  renderStatus(await res.json());
}

async function postAction(action) {
  const res = await fetch(`/api/simulate/${action}`, { method: "POST" });
  renderStatus(await res.json());
}

document.querySelectorAll("button[data-action]").forEach((button) => {
  button.addEventListener("click", () => postAction(button.dataset.action));
});
document.querySelector("button[data-refresh]").addEventListener("click", fetchStatus);

fetchStatus();
setInterval(fetchStatus, 5000);

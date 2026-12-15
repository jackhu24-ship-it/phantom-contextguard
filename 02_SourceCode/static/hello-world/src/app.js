import { invoke } from "@forge/bridge";

const statusEl = document.getElementById("status");
const dashboardEl = document.getElementById("dashboard");
const refreshBtn = document.getElementById("refresh-btn");

function esc(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderReport(data) {
  if (!data || data.error) {
    statusEl.textContent = "Audit error";
    dashboardEl.innerHTML = `<div class="alert">${esc(data && data.error ? data.error : "Unknown error")}</div>`;
    return;
  }

  const passed = Boolean(data.releaseGatePassed);
  const verdictClass = passed ? "pass" : "warn";
  const verdictLabel = passed ? "PASS • RELEASE READY" : "NEEDS CONTEXT • BLOCKED";

  const presentHtml = (data.presentSections || []).length
    ? data.presentSections.map((s) => `<li class="ok-item">✓ ${esc(s)}</li>`).join("")
    : `<li class="muted">None detected yet</li>`;

  const missingHtml = (data.missingSections || []).length
    ? data.missingSections.map((s) => `<li class="miss-item">✕ ${esc(s)}</li>`).join("")
    : `<li class="ok-item">All 4 required sections present!</li>`;

  const flagsHtml = (data.riskFlags || []).length
    ? data.riskFlags
        .map((f) => `<div class="flag-row"><span>⚠ ${esc(f.label)}</span><span class="weight">+${esc(f.weight)}</span></div>`)
        .join("")
    : `<div class="muted">No high-risk surface flags detected.</div>`;

  const recsHtml = (data.recommendations || []).length
    ? data.recommendations.map((r) => `<li>${esc(r)}</li>`).join("")
    : `<li class="ok-item">Ready for deployment gate sign-off.</li>`;

  statusEl.textContent = `${data.issueKey} • ${data.status} • Priority: ${data.priority}`;

  dashboardEl.innerHTML = `
    <div class="verdict-row">
      <span class="badge ${verdictClass}">${verdictLabel}</span>
      <span class="mcp-tag">Rovo + MCP Active</span>
    </div>

    <div class="kpi-grid">
      <div class="kpi">
        <div class="kpi-label">Readiness Score</div>
        <div class="kpi-value">${esc(data.readinessScore)}%</div>
        <progress class="kpi-progress ${passed ? "prog-pass" : "prog-warn"}" max="100" value="${Number(data.readinessScore) || 0}"></progress>
      </div>
      <div class="kpi">
        <div class="kpi-label">Completeness</div>
        <div class="kpi-value">${esc(data.contextCompleteness)}%</div>
        <progress class="kpi-progress prog-info" max="100" value="${Number(data.contextCompleteness) || 0}"></progress>
      </div>
      <div class="kpi">
        <div class="kpi-label">Risk Exposure</div>
        <div class="kpi-value">${esc(data.riskScore)}</div>
        <progress class="kpi-progress prog-risk" max="100" value="${Number(data.riskScore) || 0}"></progress>
      </div>
    </div>

    <div class="split-grid">
      <div class="panel-box">
        <h4>Present Evidence</h4>
        <ul>${presentHtml}</ul>
      </div>
      <div class="panel-box">
        <h4>Missing Gate Sections</h4>
        <ul>${missingHtml}</ul>
      </div>
    </div>

    <div class="panel-box">
      <h4>Deterministic Risk Flags</h4>
      ${flagsHtml}
    </div>

    <div class="panel-box">
      <h4>Actionable Recommendations</h4>
      <ul>${recsHtml}</ul>
    </div>
  `;
}

async function runAudit() {
  refreshBtn.disabled = true;
  refreshBtn.textContent = "Auditing...";
  statusEl.textContent = "Running deterministic context audit via Forge Resolver...";
  try {
    const result = await invoke("getIssueContextAudit");
    renderReport(result);
  } catch (err) {
    statusEl.textContent = "Audit failed";
    dashboardEl.innerHTML = `<div class="alert">${esc(err && err.message ? err.message : String(err))}</div>`;
  } finally {
    refreshBtn.disabled = false;
    refreshBtn.textContent = "Re-run Audit";
  }
}

refreshBtn.addEventListener("click", runAudit);
runAudit();

/**
 * Deterministic Context Intelligence & Release Gate Analyzer for Atlassian Jira / Rovo / MCP.
 */

const REQUIRED_SECTIONS = [
  { key: "acceptance", label: "Acceptance Criteria", patterns: [/acceptance\s+criteria/i, /\bgiven\b.*\bwhen\b.*\bthen\b/i, /\bAC\b\s*[:\-]/] },
  { key: "tests", label: "Test / Verification Evidence", patterns: [/\btest(s|ing)?\b/i, /\bverify|verification\b/i, /\bqa\b/i, /\bcoverage\b/i] },
  { key: "rollback", label: "Rollback / Mitigation Plan", patterns: [/\brollback\b/i, /\bmitigat(e|ion)\b/i, /\brevert\b/i, /\bfallback\b/i] },
  { key: "scope", label: "Technical Scope / Affected Components", patterns: [/\bscope\b/i, /\bcomponent(s)?\b/i, /\bmodule(s)?\b/i, /\bapi\b/i, /\bdatabase\b/i] },
];

const RISK_PATTERNS = [
  { id: "HIGH_RISK_AUTH", weight: 25, label: "Security / Auth / Permission surface", pattern: /\b(auth|oauth|token|secret|password|permission|acl|rbac|security)\b/i },
  { id: "HIGH_RISK_SCHEMA", weight: 20, label: "Database schema / migration change", pattern: /\b(migration|schema|drop\s+table|alter\s+table|database|sql)\b/i },
  { id: "HIGH_RISK_PAYMENT", weight: 25, label: "Billing / Payment / Financial flow", pattern: /\b(payment|billing|invoice|stripe|refund|checkout)\b/i },
  { id: "HIGH_RISK_BREAKING", weight: 20, label: "Breaking API or contract change", pattern: /\b(breaking\s+change|deprecate|remove\s+endpoint|v2)\b/i },
];

function extractPlainText(description) {
  if (!description) return "";
  if (typeof description === "string") return description;
  // Handle Atlassian Document Format (ADF) JSON recursively
  if (typeof description === "object") {
    const parts = [];
    const walk = (node) => {
      if (!node || typeof node !== "object") return;
      if (typeof node.text === "string") parts.push(node.text);
      if (Array.isArray(node.content)) node.content.forEach(walk);
    };
    walk(description);
    return parts.join(" ");
  }
  return String(description);
}

function analyzeIssuePayload(issue) {
  const fields = (issue && issue.fields) || {};
  const key = (issue && issue.key) || "UNKNOWN";
  const summary = String(fields.summary || "").trim();
  const descriptionText = extractPlainText(fields.description).trim();
  const combined = `${summary}\n${descriptionText}`.trim();
  const labels = Array.isArray(fields.labels) ? fields.labels : [];
  const priority = (fields.priority && fields.priority.name) || "Medium";
  const status = (fields.status && fields.status.name) || "To Do";

  const presentSections = [];
  const missingSections = [];
  for (const sec of REQUIRED_SECTIONS) {
    if (sec.patterns.some((rx) => rx.test(combined))) {
      presentSections.push(sec.label);
    } else {
      missingSections.push(sec.label);
    }
  }

  const riskFlags = [];
  let riskScore = 0;
  for (const rp of RISK_PATTERNS) {
    if (rp.pattern.test(combined)) {
      riskFlags.push({ id: rp.id, label: rp.label, weight: rp.weight });
      riskScore += rp.weight;
    }
  }
  if (combined.length < 40) {
    riskFlags.push({ id: "SPARSE_CONTEXT", label: "Insufficient issue context (< 40 chars)", weight: 25 });
    riskScore += 25;
  }

  const contextCompleteness = Math.round((presentSections.length / REQUIRED_SECTIONS.length) * 100);
  const readinessScore = Math.max(0, Math.min(100, contextCompleteness - Math.round(riskScore * 0.25) + (labels.length > 0 ? 5 : 0)));
  const releaseGatePassed = missingSections.length === 0 && combined.length >= 40;

  return {
    issueKey: key,
    summary,
    status,
    priority,
    labels,
    contextCompleteness,
    readinessScore,
    riskScore: Math.min(100, riskScore),
    presentSections,
    missingSections,
    riskFlags,
    releaseGatePassed,
    verdict: releaseGatePassed ? "PASS" : "NEEDS_CONTEXT",
    recommendations: missingSections.map((m) => `Add ${m} to issue ${key} before release.`),
  };
}

module.exports = {
  extractPlainText,
  analyzeIssuePayload,
};

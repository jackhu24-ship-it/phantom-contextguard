const test = require("node:test");
const assert = require("node:assert/strict");
const { extractPlainText, analyzeIssuePayload } = require("../src/analyzer");

test("extractPlainText flattens ADF JSON", () => {
  const adf = {
    type: "doc",
    content: [
      { type: "paragraph", content: [{ type: "text", text: "Acceptance Criteria: all tests pass." }] },
      { type: "paragraph", content: [{ type: "text", text: "Rollback: revert commit." }] },
    ],
  };
  const txt = extractPlainText(adf);
  assert.match(txt, /Acceptance Criteria/);
  assert.match(txt, /Rollback/);
});

test("analyzeIssuePayload passes release gate when all 4 sections are present", () => {
  const issue = {
    key: "PHANTOM-42",
    fields: {
      summary: "Upgrade OAuth token rotation module",
      labels: ["security", "release"],
      priority: { name: "High" },
      status: { name: "In Review" },
      description:
        "Scope: auth API module. Acceptance Criteria: Given valid token, when rotated, then old token is revoked. Testing: unit + integration coverage verified. Rollback: revert Helm release.",
    },
  };
  const report = analyzeIssuePayload(issue);
  assert.equal(report.issueKey, "PHANTOM-42");
  assert.equal(report.contextCompleteness, 100);
  assert.equal(report.releaseGatePassed, true);
  assert.equal(report.verdict, "PASS");
  assert.ok(report.riskFlags.some((f) => f.id === "HIGH_RISK_AUTH"));
});

test("analyzeIssuePayload flags missing context on sparse ticket", () => {
  const issue = {
    key: "PHANTOM-99",
    fields: {
      summary: "Fix bug",
      description: "pls fix asap",
    },
  };
  const report = analyzeIssuePayload(issue);
  assert.equal(report.releaseGatePassed, false);
  assert.equal(report.verdict, "NEEDS_CONTEXT");
  assert.equal(report.missingSections.length, 4);
  assert.ok(report.riskFlags.some((f) => f.id === "SPARSE_CONTEXT"));
});

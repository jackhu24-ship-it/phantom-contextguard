const ResolverModule = require("@forge/resolver");
const Resolver = ResolverModule.default || ResolverModule;
const api = require("@forge/api");
const { analyzeIssuePayload } = require("./analyzer");

const resolver = new Resolver();

async function fetchJiraIssue(issueKey) {
  const res = await api.asUser().requestJira(api.route`/rest/api/3/issue/${issueKey}`);
  if (!res.ok) {
    throw new Error(`Jira API returned ${res.status} for ${issueKey}`);
  }
  return res.json();
}

resolver.define("getIssueContextAudit", async (req) => {
  const issueKey = req.context && req.context.extension && req.context.extension.issue && req.context.extension.issue.key;
  if (!issueKey) {
    return { error: "No issueKey found in Forge extension context." };
  }
  const issue = await fetchJiraIssue(issueKey);
  return analyzeIssuePayload(issue);
});

exports.handler = resolver.getDefinitions();

exports.analyzeIssueContext = async (payload) => {
  const issueKey = payload && payload.issueKey;
  if (!issueKey) {
    return { error: "issueKey is required." };
  }
  const issue = await fetchJiraIssue(issueKey);
  return analyzeIssuePayload(issue);
};

exports.verifyReleaseGate = async (payload) => {
  const issueKey = payload && payload.issueKey;
  if (!issueKey) {
    return { error: "issueKey is required." };
  }
  const issue = await fetchJiraIssue(issueKey);
  const report = analyzeIssuePayload(issue);
  return {
    issueKey: report.issueKey,
    releaseGatePassed: report.releaseGatePassed,
    verdict: report.verdict,
    readinessScore: report.readinessScore,
    missingSections: report.missingSections,
    riskFlags: report.riskFlags,
  };
};

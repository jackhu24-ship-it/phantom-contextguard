# -*- coding: utf-8 -*-
"""Render the PHANToM ContextGuard 10-page technical dossier to a vector PDF (A4)."""

import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
HTML_PATH = BASE / "whitepaper.html"
PDF_PATH = BASE / "PHANToM_ContextGuard_Whitepaper_v3_10pages_landscape.pdf"

PAGES = [
    # 1. Cover
    """
    <div class="page cover">
      <div class="kicker">PHANToM Grid - Sovereign Engineering Dossier</div>
      <h1>PHANToM <span class="accent">ContextGuard</span></h1>
      <div class="tagline">Deterministic Jira Release Gate, Rovo Agent &amp; MCP Server - Runs on Atlassian with Zero External Egress</div>
      <div class="cover-grid">
        <div class="cover-cell"><b>Event</b><br>Codegeist 2026 (Atlassian / Devpost)</div>
        <div class="cover-cell"><b>Deadline</b><br>2026-12-22 12:00 PST</div>
        <div class="cover-cell"><b>Version</b><br>2.3.0 (Production)</div>
        <div class="cover-cell"><b>App ID</b><br>ari:cloud:ecosystem::app/a42d0602-1073-48f2-b6b0-05b811979f67</div>
        <div class="cover-cell"><b>Category</b><br>Apps for Software Teams</div>
        <div class="cover-cell"><b>Bonus Prizes</b><br>Best Agents / Best Atlassian MCP</div>
      </div>
      <div class="callout big">Deterministic, sub-millisecond engineering context auditing inside Jira: no LLM round-trip,
      no external egress, no personal data storage, reproducible release verdicts.</div>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">1 / 10</span></div>
    </div>
    """,
    # 2. Problem
    """
    <div class="page">
      <div class="kicker">Section 01</div><h2>The Release Readiness Gap</h2>
      <p>Engineering teams lose velocity and introduce production incidents when Jira issues advance toward
      release without verified <b>Acceptance Criteria</b>, <b>Testing Evidence</b>, <b>Rollback Plans</b>, or clear
      <b>Technical Scope</b>. Tickets move from In Review to Done because a comment says "looks good", not because
      the evidence exists.</p>
      <h3>Why current approaches fail</h3>
      <ul>
        <li><b>LLM-generated approvals are non-deterministic.</b> The same issue can receive different verdicts on
        different runs, and no reviewer can reproduce the decision.</li>
        <li><b>Checklists are manual.</b> Reviewers skim long descriptions; missing rollback plans slip through.</li>
        <li><b>Context is scattered.</b> Scope lives in comments, tests live in CI, rollback lives in a wiki page.</li>
        <li><b>Risk surfaces are invisible.</b> Auth, schema, payment, and breaking-API changes look like ordinary tickets.</li>
      </ul>
      <h3>Design goal</h3>
      <p>Make release readiness a <b>deterministic, auditable function of the issue itself</b>: same input, same verdict,
      always explainable, fully inside Atlassian.</p>
      <div class="callout">Every Jira issue that reaches release without verified context is a production incident
      waiting to happen.</div>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">2 / 10</span></div>
    </div>
    """,
    # 3. Solution
    """
    <div class="page">
      <div class="kicker">Section 02</div><h2>Solution Overview</h2>
      <p><b>PHANToM ContextGuard</b> brings deterministic, sub-millisecond engineering context auditing directly
      into Jira. Three surfaces share a single engine:</p>
      <table>
        <tr><th>Surface</th><th>Forge module</th><th>What it does</th></tr>
        <tr><td>Jira Issue Panel</td><td><code>jira:issuePanel</code> (Custom UI)</td>
            <td>Live readiness scoring, completeness auditing, risk surface detection, one-click re-audit.</td></tr>
        <tr><td>Rovo Agent</td><td><code>rovo:agent</code></td>
            <td>Context-aware engineering triage and release checklist generation.</td></tr>
        <tr><td>Atlassian MCP Server</td><td><code>rovo:mcp</code></td>
            <td>Exposes <code>analyze-issue-context</code> and <code>verify-release-gate</code> as tools for AI workflows.</td></tr>
      </table>
      <h3>User journey</h3>
      <ul>
        <li><b>Engineer</b> opens any Jira issue and immediately sees readiness score, missing sections and risk flags.</li>
        <li><b>Reviewer</b> re-runs the audit after edits; the badge flips from NEEDS CONTEXT to PASS only when evidence exists.</li>
        <li><b>AI workflow</b> calls the same tools through the MCP server or Rovo agent, sharing one source of truth.</li>
      </ul>
      <div class="callout"><b>Single engine, three surfaces:</b> the panel, the agent and the MCP server all call the
      same deterministic analyzer, so humans and agents can never disagree.</div>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">3 / 10</span></div>
    </div>
    """,
    # 4. Architecture
    """
    <div class="page">
      <div class="kicker">Section 03</div><h2>System Architecture</h2>
      <h3>Runtime topology</h3>
      <ul>
        <li><b>Platform:</b> Atlassian Forge <code>nodejs22.x</code>, Runs on Atlassian eligible, zero external egress.</li>
        <li><b>UI:</b> Custom UI (<code>styles.css</code> + bundled <code>app.js</code>) using <code>@forge/bridge</code>,
            invoking Forge Resolver <code>getIssueContextAudit</code>.</li>
        <li><b>Resolver:</b> <code>@forge/resolver</code> (CommonJS <code>.default</code> interop verified live).</li>
        <li><b>Agent / MCP:</b> <code>rovo:agent</code> and <code>rovo:mcp</code> modules backed by the same analyzer.</li>
      </ul>
      <h3>Data flow</h3>
      <ol>
        <li>Panel requests issue fields through <code>@forge/api</code> (Jira REST inside Forge).</li>
        <li>ADF description is flattened to plain text recursively.</li>
        <li>The analyzer evaluates 4 required sections and weighted risk flags.</li>
        <li>A typed audit report (JSON Schema draft 2020-12) returns to the UI for rendering.</li>
      </ol>
      <h3>Engineering principles</h3>
      <ul>
        <li>No external network calls, no hidden state, stateless per invocation.</li>
        <li>Pure functions in <code>src/analyzer.js</code>, unit tested with <code>node --test</code>.</li>
        <li>Contract-first: the report schema is the interface between surfaces.</li>
      </ul>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">4 / 10</span></div>
    </div>
    """,
    # 5. Scoring model
    """
    <div class="page">
      <div class="kicker">Section 04</div><h2>Deterministic Scoring Model</h2>
      <h3>Required sections</h3>
      <table>
        <tr><th>Gate section</th><th>Detected as</th></tr>
        <tr><td>Acceptance Criteria</td><td>Explicit section with verifiable conditions</td></tr>
        <tr><td>Test / Verification Evidence</td><td>Unit, integration or manual test evidence</td></tr>
        <tr><td>Rollback / Mitigation Plan</td><td>Revert, feature flag or drain procedure</td></tr>
        <tr><td>Technical Scope / Affected Components</td><td>Modules, APIs or surfaces touched</td></tr>
      </table>
      <h3>Weighted risk flags</h3>
      <ul>
        <li><code>HIGH_RISK_AUTH</code> - authentication, tokens, OAuth, permissions.</li>
        <li><code>HIGH_RISK_SCHEMA</code> - database or API schema changes.</li>
        <li><code>HIGH_RISK_PAYMENT</code> - billing, checkout, money movement.</li>
        <li><code>HIGH_RISK_BREAKING</code> - breaking API or contract changes.</li>
        <li><code>SPARSE_CONTEXT</code> - description under 40 characters.</li>
      </ul>
      <h3>Report contract</h3>
      <p><code>contextCompleteness</code>, <code>readinessScore</code>, <code>riskScore</code>, <code>presentSections</code>,
      <code>missingSections</code>, <code>riskFlags</code>, <code>releaseGatePassed</code>, <code>verdict</code>,
      <code>recommendations</code> - validated by <code>04_Data_Models/issue_audit_schema.json</code>.</p>
      <div class="callout"><b>Why deterministic?</b> No LLM round-trip is involved in the gate decision. The same issue
      payload always produces the same verdict, which makes every approval auditable and reproducible.</div>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">5 / 10</span></div>
    </div>
    """,
    # 6. Security
    """
    <div class="page">
      <div class="kicker">Section 05</div><h2>Security &amp; Compliance Posture</h2>
      <table>
        <tr><th>Control</th><th>Posture</th><th>Evidence</th></tr>
        <tr><td>Runs on Atlassian</td><td>Eligible - no external egress</td><td>No <code>permissions.external</code>; v2.0.0 to v2.3.0 verified</td></tr>
        <tr><td>Personal data</td><td>Zero storage - stateless evaluation</td><td>Personal Data Declaration: No</td></tr>
        <tr><td>Least privilege</td><td>3 scopes only</td><td><code>read:jira-work</code>, <code>write:jira-work</code>, <code>read:confluence-content.summary</code></td></tr>
        <tr><td>CSP</td><td>Strict - no unsafe-inline</td><td>External stylesheet, bundled script, native progress elements</td></tr>
        <tr><td>Secrets</td><td>None stored</td><td>No API keys or tokens in the app</td></tr>
      </table>
      <h3>Threat considerations</h3>
      <ul>
        <li><b>Prompt injection:</b> not applicable to the gate - the analyzer is deterministic, not an LLM.</li>
        <li><b>Data exfiltration:</b> no outbound network path exists in the app.</li>
        <li><b>Privilege escalation:</b> scopes limited to Jira work read/write and Confluence summary read.</li>
        <li><b>Residue:</b> no persistence; nothing to wipe between invocations.</li>
      </ul>
      <div class="callout">Judges can verify the posture directly from <code>manifest.yml</code>: no external permissions,
      no secrets, minimal scopes.</div>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">6 / 10</span></div>
    </div>
    """,
    # 7. Verification
    """
    <div class="page">
      <div class="kicker">Section 06</div><h2>Verification Evidence</h2>
      <table>
        <tr><th>Check</th><th>Result</th><th>Method</th></tr>
        <tr><td>Unit tests</td><td>3 / 3 PASS, 0 fail, 0 skipped</td><td><code>node --test tests/contextguard.test.cjs</code></td></tr>
        <tr><td>Audit latency</td><td>0.0034 ms average per payload</td><td>10,000-iteration micro-benchmark of <code>analyzeIssuePayload</code></td></tr>
        <tr><td>Production deployment</td><td>v2.3.0 live on jackhu24.atlassian.net</td><td>Forge production environment</td></tr>
        <tr><td>Live issue verification</td><td>Issue Panel rendered on KAN-1</td><td>Recorded in 03_Tests/TEST_REPORT.md</td></tr>
        <tr><td>Coverage</td><td>ADF flattening, gate pass, sparse flag</td><td>Three deterministic test cases</td></tr>
      </table>
      <h3>Test cases</h3>
      <ul>
        <li><code>extractPlainText</code> flattens nested ADF JSON into plain text.</li>
        <li><code>analyzeIssuePayload</code> passes when all 4 sections exist and still flags <code>HIGH_RISK_AUTH</code>.</li>
        <li><code>analyzeIssuePayload</code> flags 4 missing sections and <code>SPARSE_CONTEXT</code> on a sparse ticket.</li>
      </ul>
      <div class="callout"><b>Reproducibility:</b> every number above can be re-run offline with <code>npm test</code> -
      no network, no credentials, no Jira account required for the unit layer.</div>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">7 / 10</span></div>
    </div>
    """,
    # 8. Judging mapping
    """
    <div class="page">
      <div class="kicker">Section 07</div><h2>Judging Criteria Mapping</h2>
      <table>
        <tr><th>Criterion (20% each)</th><th>How ContextGuard scores</th></tr>
        <tr><td>Technological Implementation</td><td>Real Forge app with resolver, Custom UI, Rovo agent, MCP server and a tested pure-function core - not a wrapper.</td></tr>
        <tr><td>Design</td><td>Coherent product experience: panel states (BLOCKED / PASS), progress bars, missing-section list, risk badges, one-click re-audit.</td></tr>
        <tr><td>Potential Impact</td><td>Solves a real problem for every Jira team: unverifiable release approvals; deterministic verdicts replace subjective sign-off.</td></tr>
        <tr><td>Innovation / Idea</td><td>Deterministic release gate as an agent tool: the same audit serves humans, Rovo and MCP-compatible AIs.</td></tr>
        <tr><td>Presentation</td><td>Narrated 1440P walkthrough: problem, live gate, agent/MCP, results - concise and reproducible.</td></tr>
      </table>
      <h3>Differentiation</h3>
      <ul>
        <li>LLM-free decision core: auditable and reproducible by construction.</li>
        <li>Triple surface (panel + Rovo + MCP) from one engine.</li>
        <li>Zero egress and zero PII: enterprise-ready by default.</li>
      </ul>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">8 / 10</span></div>
    </div>
    """,
    # 9. Category & bonus
    """
    <div class="page">
      <div class="kicker">Section 08</div><h2>Category &amp; Bonus Prize Positioning</h2>
      <table>
        <tr><th>Track</th><th>Eligibility argument</th></tr>
        <tr><td>Apps for Software Teams (main category)</td><td>Gives dev teams the context to ship with confidence: smarter reviews, issue triage that understands what matters, release awareness.</td></tr>
        <tr><td>Best Agents - Rovo / Assignable agents</td><td>Forge app including the <code>rovo:agent</code> module.</td></tr>
        <tr><td>Best app with Atlassian MCP</td><td>Forge app exposing tools via the Atlassian MCP server using <code>rovo:mcp</code>.</td></tr>
      </table>
      <h3>Why this category fits</h3>
      <ul>
        <li>The primary user is an engineering team shipping Jira issues.</li>
        <li>The core value is context for release decisions, exactly the theme of Codegeist 2026.</li>
        <li>The agent and MCP surfaces make the same context available to AI teammates.</li>
      </ul>
      <h3>Required submission elements</h3>
      <ul>
        <li>Installation link for judges (production Jira).</li>
        <li>Public YouTube demo video under 5 minutes.</li>
        <li>Category and bonus selections on Devpost.</li>
        <li>Explanation of how the project meets the main technology requirement.</li>
      </ul>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">9 / 10</span></div>
    </div>
    """,
    # 10. Roadmap & references
    """
    <div class="page">
      <div class="kicker">Section 09</div><h2>Roadmap &amp; References</h2>
      <div class="two-col">
      <div class="col">
      <h3>What is next</h3>
      <ul>
        <li>Automated PR and Confluence cross-referencing for the release gate.</li>
        <li>Team-level trend dashboards (readiness over time, recurring risk surfaces).</li>
        <li>Marketplace publication and configurable policy profiles.</li>
      </ul>
      <h3>Milestones</h3>
      <table>
        <tr><th>Window</th><th>Milestone</th></tr>
        <tr><td>2027 Q1</td><td>PR / Confluence cross-reference in the gate</td></tr>
        <tr><td>2027 Q2</td><td>Team trend dashboards</td></tr>
        <tr><td>2027 Q3</td><td>Marketplace listing</td></tr>
        <tr><td>2027 Q4</td><td>Configurable policy profiles</td></tr>
      </table>
      </div>
      <div class="col">
      <h3>Official references</h3>
      <table>
        <tr><th>Artifact</th><th>Location</th></tr>
        <tr><td>Devpost project</td><td>https://devpost.com/software/phantom-contextguard</td></tr>
        <tr><td>GitHub repository (public)</td><td>https://github.com/jackhu24-ship-it/phantom-contextguard</td></tr>
        <tr><td>Demo video (YouTube)</td><td>https://youtu.be/hQP0UQfr5Bw</td></tr>
        <tr><td>Installation link</td><td><code>01_Specs/forge_installation_link.txt</code></td></tr>
        <tr><td>Submitted URL receipt</td><td><code>09_Submissions/SUBMITTED_URL.txt</code></td></tr>
        <tr><td>Audit report</td><td><code>09_Submissions/AUDIT_REPORT_20261220.md</code></td></tr>
      </table>
      </div>
      </div>
      <div class="callout big">PHANToM ContextGuard - deterministic release intelligence for every Jira team.
      Built for Codegeist 2026 by Jack Hu and the PHANToM Grid agent fleet.</div>
      <div class="footer"><span>PHANToM ContextGuard - Technical Whitepaper</span><span class="num">10 / 10</span></div>
    </div>
    """,
]

def _grid():
    parts = []
    for x in range(0, 961, 48):
        parts.append(f'<line x1="{x}" y1="0" x2="{x}" y2="220" stroke="#0d1a30" stroke-width="1"/>')
    for y in range(0, 221, 44):
        parts.append(f'<line x1="0" y1="{y}" x2="960" y2="{y}" stroke="#0d1a30" stroke-width="1"/>')
    return "".join(parts)


def _defs():
    return (
        '<defs><linearGradient id="g1" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#00E5FF"/><stop offset="1" stop-color="#10B981"/>'
        "</linearGradient></defs>"
    )


ILLUS_BODIES = {
    "shield": (
        '<path d="M480 36 L568 68 V132 Q568 184 480 204 Q392 184 392 132 V68 Z" fill="#0891b2" fill-opacity="0.08" stroke="url(#g1)" stroke-width="3"/>'
        '<path d="M446 120 L472 146 L520 92" fill="none" stroke="#10B981" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="300" cy="110" r="7" fill="#00E5FF"/><circle cx="660" cy="110" r="7" fill="#00E5FF"/>'
        '<line x1="308" y1="110" x2="388" y2="110" stroke="#134e63" stroke-width="2" stroke-dasharray="6 6"/>'
        '<line x1="572" y1="110" x2="652" y2="110" stroke="#134e63" stroke-width="2" stroke-dasharray="6 6"/>'
    ),
    "pipeline": (
        '<line x1="80" y1="110" x2="400" y2="110" stroke="#00E5FF" stroke-width="3"/>'
        '<line x1="560" y1="110" x2="880" y2="110" stroke="#334155" stroke-width="3" stroke-dasharray="8 8"/>'
        '<line x1="440" y1="86" x2="480" y2="134" stroke="#F87171" stroke-width="4"/>'
        '<line x1="480" y1="86" x2="440" y2="134" stroke="#F87171" stroke-width="4"/>'
        '<path d="M300 60 L330 110 L270 110 Z" fill="none" stroke="#FBBF24" stroke-width="3"/>'
        '<line x1="300" y1="78" x2="300" y2="94" stroke="#FBBF24" stroke-width="3"/><circle cx="300" cy="102" r="2.5" fill="#FBBF24"/>'
        '<path d="M680 60 L710 110 L650 110 Z" fill="none" stroke="#FBBF24" stroke-width="3"/>'
        '<line x1="680" y1="78" x2="680" y2="94" stroke="#FBBF24" stroke-width="3"/><circle cx="680" cy="102" r="2.5" fill="#FBBF24"/>'
    ),
    "surfaces": (
        '<rect x="70" y="78" width="130" height="64" rx="8" fill="#0a1424" stroke="#00E5FF" stroke-width="2"/>'
        '<rect x="240" y="78" width="130" height="64" rx="8" fill="#0a1424" stroke="#00E5FF" stroke-width="2"/>'
        '<rect x="410" y="78" width="130" height="64" rx="8" fill="#0a1424" stroke="#00E5FF" stroke-width="2"/>'
        '<circle cx="100" cy="100" r="5" fill="#00E5FF"/><circle cx="270" cy="100" r="5" fill="#00E5FF"/><circle cx="440" cy="100" r="5" fill="#00E5FF"/>'
        '<path d="M200 110 L236 110" stroke="#334155" stroke-width="2"/><path d="M370 110 L406 110" stroke="#334155" stroke-width="2"/>'
        '<path d="M540 110 L596 110" stroke="#334155" stroke-width="2"/>'
        '<path d="M596 110 l-10 -5 v10 z" fill="#10B981"/>'
        '<rect x="600" y="66" width="120" height="88" rx="12" fill="#10B981" fill-opacity="0.10" stroke="#10B981" stroke-width="3"/>'
        '<circle cx="660" cy="110" r="22" fill="none" stroke="#10B981" stroke-width="3"/>'
        '<circle cx="660" cy="110" r="7" fill="#10B981"/>'
    ),
    "hex": (
        '<rect x="330" y="40" width="300" height="140" rx="24" fill="none" stroke="url(#g1)" stroke-width="3" stroke-dasharray="10 6"/>'
        '<circle cx="420" cy="90" r="12" fill="#0a1424" stroke="#00E5FF" stroke-width="2"/>'
        '<circle cx="540" cy="90" r="12" fill="#0a1424" stroke="#00E5FF" stroke-width="2"/>'
        '<circle cx="480" cy="140" r="12" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
        '<line x1="432" y1="95" x2="528" y2="95" stroke="#134e63" stroke-width="2"/>'
        '<line x1="426" y1="100" x2="470" y2="132" stroke="#134e63" stroke-width="2"/>'
        '<line x1="534" y1="100" x2="490" y2="132" stroke="#134e63" stroke-width="2"/>'
        '<rect x="600" y="120" width="34" height="26" rx="4" fill="#FBBF24"/>'
        '<path d="M606 120 v-10 a11 11 0 0 1 22 0 v10" fill="none" stroke="#FBBF24" stroke-width="3"/>'
    ),
    "gauge": (
        '<path d="M280 170 A200 200 0 0 1 680 170" fill="none" stroke="#1e3a5f" stroke-width="10"/>'
        '<path d="M280 170 A200 200 0 0 1 610 55" fill="none" stroke="url(#g1)" stroke-width="10" stroke-linecap="round"/>'
        '<line x1="480" y1="170" x2="612" y2="74" stroke="#10B981" stroke-width="4"/>'
        '<circle cx="480" cy="170" r="9" fill="#10B981"/>'
        '<line x1="330" y1="132" x2="318" y2="124" stroke="#334155" stroke-width="3"/>'
        '<line x1="480" y1="90" x2="480" y2="76" stroke="#334155" stroke-width="3"/>'
        '<line x1="630" y1="132" x2="642" y2="124" stroke="#334155" stroke-width="3"/>'
    ),
    "lock": (
        '<path d="M480 30 L580 66 V140 Q580 196 480 210 Q380 196 380 140 V66 Z" fill="#0891b2" fill-opacity="0.06" stroke="url(#g1)" stroke-width="3"/>'
        '<rect x="452" y="112" width="56" height="44" rx="6" fill="#FBBF24"/>'
        '<path d="M462 112 v-14 a18 18 0 0 1 36 0 v14" fill="none" stroke="#FBBF24" stroke-width="5"/>'
        '<path d="M120 70 L340 70 L362 92" fill="none" stroke="#F87171" stroke-width="2"/>'
        '<path d="M120 110 L320 110" fill="none" stroke="#F87171" stroke-width="2"/>'
        '<path d="M120 150 L340 150 L362 128" fill="none" stroke="#F87171" stroke-width="2"/>'
        '<path d="M362 92 l-12 2 6 9 z" fill="#F87171"/><path d="M320 110 l12 -5 v10 z" fill="#F87171"/><path d="M362 128 l-12 -2 6 -9 z" fill="#F87171"/>'
    ),
    "checks": (
        '<rect x="100" y="50" width="150" height="56" rx="8" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
        '<rect x="280" y="50" width="150" height="56" rx="8" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
        '<rect x="460" y="50" width="150" height="56" rx="8" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
        '<rect x="100" y="120" width="150" height="56" rx="8" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
        '<rect x="280" y="120" width="150" height="56" rx="8" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
        '<rect x="460" y="120" width="150" height="56" rx="8" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
        + "".join(
            f'<path d="M{x} 78 l10 10 l20 -22" fill="none" stroke="#10B981" stroke-width="4" stroke-linecap="round"/>'
            for x in (140, 320, 500)
        )
        + "".join(
            f'<path d="M{x} 148 l10 10 l20 -22" fill="none" stroke="#10B981" stroke-width="4" stroke-linecap="round"/>'
            for x in (140, 320, 500)
        )
        + '<circle cx="780" cy="110" r="54" fill="none" stroke="#00E5FF" stroke-width="3"/>'
        '<line x1="780" y1="110" x2="780" y2="76" stroke="#00E5FF" stroke-width="3"/>'
        '<line x1="780" y1="110" x2="806" y2="124" stroke="#10B981" stroke-width="3"/>'
        '<circle cx="780" cy="110" r="5" fill="#00E5FF"/>'
        '<rect x="766" y="40" width="28" height="10" rx="4" fill="#00E5FF"/>'
    ),
    "radar": (
        '<polygon points="480,30 556,85 527,175 433,175 404,85" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>'
        '<polygon points="480,58 528,93 510,151 450,151 432,93" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>'
        '<polygon points="480,86 500,101 493,127 467,127 460,101" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>'
        '<polygon points="480,40 540,90 500,160 445,150 420,80" fill="#00E5FF" fill-opacity="0.12" stroke="#00E5FF" stroke-width="2"/>'
        + "".join(
            f'<line x1="480" y1="110" x2="{x}" y2="{y}" stroke="#1e3a5f" stroke-width="1.5"/>'
            for x, y in ((480, 30), (556, 85), (527, 175), (433, 175), (404, 85))
        )
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="4" fill="#10B981"/>'
            for x, y in ((480, 40), (540, 90), (500, 160), (445, 150), (420, 80))
        )
    ),
    "trophy": (
        '<path d="M430 50 H530 V104 Q530 152 480 152 Q430 152 430 104 Z" fill="#FBBF24" fill-opacity="0.12" stroke="#FBBF24" stroke-width="3"/>'
        '<path d="M430 66 H400 Q378 66 378 92 Q378 118 430 120" fill="none" stroke="#FBBF24" stroke-width="3"/>'
        '<path d="M530 66 H560 Q582 66 582 92 Q582 118 530 120" fill="none" stroke="#FBBF24" stroke-width="3"/>'
        '<rect x="466" y="152" width="28" height="26" fill="#FBBF24"/>'
        '<rect x="436" y="178" width="88" height="12" rx="4" fill="#FBBF24"/>'
        '<path d="M480 20 l6 12 l13 2 l-9 9 l2 13 l-12 -6 l-12 6 l2 -13 l-9 -9 l13 -2 z" fill="#00E5FF"/>'
        '<circle cx="200" cy="60" r="4" fill="#00E5FF"/><circle cx="760" cy="70" r="4" fill="#10B981"/>'
        '<circle cx="240" cy="160" r="3" fill="#10B981"/><circle cx="720" cy="160" r="3" fill="#00E5FF"/>'
    ),
    "road": (
        '<polyline points="100,170 300,140 500,118 700,80 860,48" fill="none" stroke="url(#g1)" stroke-width="3"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="8" fill="#050912" stroke="#00E5FF" stroke-width="3"/>'
            for x, y in ((100, 170), (300, 140), (500, 118), (700, 80), (860, 48))
        )
        + '<path d="M700 80 V36 L744 48 L700 60" fill="#10B981" fill-opacity="0.25" stroke="#10B981" stroke-width="2"/>'
        '<path d="M860 48 V10 L904 22 L860 34" fill="#00E5FF" fill-opacity="0.25" stroke="#00E5FF" stroke-width="2"/>'
    ),
}

ILLUS_ORDER = ["shield", "pipeline", "surfaces", "hex", "gauge", "lock", "checks", "radar", "trophy", "road"]


# --- Labeled vector illustrations (semantic override) ---
def _t(x, y, s, size=13, fill="#94a3b8", anchor="middle", bold=False):
    w = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}"{w} '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def _box(x, y, w, h, label, color="#00E5FF", sub=None):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0a1424" '
         f'stroke="{color}" stroke-width="2"/>')
    s += _t(x + w // 2, y + h // 2 + (2 if sub else 5), label, 13, "#e2e8f0")
    if sub:
        s += _t(x + w // 2, y + h // 2 + 17, sub, 11, "#64748b")
    return s


def _arrow(x1, y1, x2, y2, color="#334155"):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2"/>'
            f'<path d="M{x2} {y2} l-9 -4 v8 z" fill="{color}"/>')


ILLUS_BODIES = {
    "shield": (
        '<path d="M480 34 L556 62 V122 Q556 170 480 186 Q404 170 404 122 V62 Z" fill="#0891b2" fill-opacity="0.08" stroke="url(#g1)" stroke-width="3"/>'
        '<path d="M450 112 L473 135 L516 90" fill="none" stroke="#10B981" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        + _box(170, 84, 140, 48, "Jira Issue Panel")
        + _box(650, 84, 140, 48, "Rovo / MCP")
        + _arrow(310, 108, 400, 108)
        + _arrow(560, 108, 650, 108)
        + _t(480, 210, "Deterministic Release Gate", 14, "#00E5FF", "middle", True)
    ),
    "pipeline": (
        _box(70, 62, 170, 50, "Acceptance", "#F87171")
        + _box(290, 62, 170, 50, "Testing", "#F87171")
        + _box(510, 62, 170, 50, "Rollback", "#10B981")
        + _box(730, 62, 170, 50, "Scope", "#10B981")
        + '<path d="M155 124 l14 14 M169 124 l-14 14" stroke="#F87171" stroke-width="3"/>'
        + '<path d="M375 124 l14 14 M389 124 l-14 14" stroke="#F87171" stroke-width="3"/>'
        + '<path d="M580 126 l10 10 l18 -22" fill="none" stroke="#10B981" stroke-width="4"/>'
        + '<path d="M800 126 l10 10 l18 -22" fill="none" stroke="#10B981" stroke-width="4"/>'
        + _t(480, 190, "Release without context = production incident", 14, "#F87171", "middle", True)
    ),
    "surfaces": (
        _box(80, 66, 150, 52, "Jira Panel")
        + _box(80, 132, 150, 52, "Rovo Agent")
        + _box(260, 132, 150, 52, "MCP Server")
        + _box(620, 88, 180, 76, "Analyzer", "#10B981", "pure functions")
        + _arrow(230, 92, 620, 108)
        + _arrow(230, 158, 620, 140)
        + _arrow(410, 158, 620, 124)
        + _t(480, 205, "One engine, three surfaces - same verdict", 13, "#94a3b8")
    ),
    "hex": (
        '<rect x="270" y="30" width="420" height="150" rx="22" fill="none" stroke="url(#g1)" stroke-width="3" stroke-dasharray="10 6"/>'
        + _box(300, 52, 150, 44, "Custom UI")
        + _box(300, 118, 150, 44, "Resolver")
        + _box(510, 52, 150, 44, "Jira API")
        + _box(510, 118, 150, 44, "Analyzer", "#10B981")
        + _arrow(450, 74, 510, 74)
        + _arrow(375, 96, 375, 118)
        + _arrow(450, 140, 510, 140)
        + '<rect x="720" y="90" width="34" height="26" rx="4" fill="#FBBF24"/>'
        + '<path d="M726 90 v-10 a11 11 0 0 1 22 0 v10" fill="none" stroke="#FBBF24" stroke-width="3"/>'
        + _t(737, 140, "No egress", 12, "#FBBF24")
        + _t(480, 205, "Forge boundary - everything stays inside Atlassian", 13, "#94a3b8")
    ),
    "gauge": (
        '<path d="M300 160 A180 180 0 0 1 660 160" fill="none" stroke="#1e3a5f" stroke-width="10"/>'
        '<path d="M300 160 A180 180 0 0 1 594 52" fill="none" stroke="url(#g1)" stroke-width="10" stroke-linecap="round"/>'
        '<line x1="480" y1="160" x2="596" y2="70" stroke="#10B981" stroke-width="4"/>'
        '<circle cx="480" cy="160" r="9" fill="#10B981"/>'
        + _t(480, 190, "readinessScore 0-100", 14, "#00E5FF", "middle", True)
        + "".join(
            f'<rect x="{x}" y="26" width="{w}" height="26" rx="6" fill="#0a1424" stroke="{c}" stroke-width="1.5"/>'
            + _t(x + w // 2, 44, lbl, 11, c)
            for x, w, lbl, c in ((180, 90, "AUTH", "#F87171"), (290, 100, "SCHEMA", "#FBBF24"),
                                (410, 110, "PAYMENT", "#F87171"), (540, 120, "BREAKING", "#FBBF24"))
        )
    ),
    "lock": (
        '<path d="M480 34 L556 62 V122 Q556 170 480 186 Q404 170 404 122 V62 Z" fill="#0891b2" fill-opacity="0.06" stroke="url(#g1)" stroke-width="3"/>'
        '<rect x="452" y="104" width="56" height="44" rx="6" fill="#FBBF24"/>'
        '<path d="M462 104 v-14 a18 18 0 0 1 36 0 v14" fill="none" stroke="#FBBF24" stroke-width="5"/>'
        + _box(120, 40, 190, 42, "Runs on Atlassian", "#10B981")
        + _box(120, 100, 190, 42, "Zero PII stored", "#10B981")
        + _box(120, 160, 190, 42, "3 least scopes", "#10B981")
        + _box(650, 100, 190, 42, "No external egress", "#F87171")
        + _arrow(310, 61, 404, 90)
        + _arrow(310, 121, 452, 121)
        + _arrow(310, 181, 404, 152)
        + _arrow(650, 121, 508, 121)
    ),
    "checks": (
        "".join(
            f'<rect x="{x}" y="{y}" width="150" height="52" rx="8" fill="#0a1424" stroke="#10B981" stroke-width="2"/>'
            + f'<path d="M{x+50} {y+26} l10 10 l20 -22" fill="none" stroke="#10B981" stroke-width="4" stroke-linecap="round"/>'
            for x in (80, 260, 440)
            for y in (45, 115)
        )
        + '<circle cx="780" cy="95" r="42" fill="none" stroke="#00E5FF" stroke-width="3"/>'
        + '<line x1="780" y1="95" x2="780" y2="68" stroke="#00E5FF" stroke-width="3"/>'
        + '<line x1="780" y1="95" x2="800" y2="106" stroke="#10B981" stroke-width="3"/>'
        + '<circle cx="780" cy="95" r="4" fill="#00E5FF"/>'
        + _t(780, 160, "0.0034 ms", 14, "#00E5FF", "middle", True)
        + _t(780, 182, "v2.3.0 live", 12, "#94a3b8")
        + _t(240, 205, "3/3 unit tests PASS - deterministic, reproducible", 13, "#10B981", "middle", True)
    ),
    "radar": (
        '<polygon points="480,30 556,85 527,175 433,175 404,85" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>'
        '<polygon points="480,58 528,93 510,151 450,151 432,93" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>'
        '<polygon points="480,86 500,101 493,127 467,127 460,101" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>'
        '<polygon points="480,40 540,90 500,160 445,150 420,80" fill="#00E5FF" fill-opacity="0.12" stroke="#00E5FF" stroke-width="2"/>'
        + "".join(
            f'<line x1="480" y1="110" x2="{x}" y2="{y}" stroke="#1e3a5f" stroke-width="1.5"/>'
            for x, y in ((480, 30), (556, 85), (527, 175), (433, 175), (404, 85))
        )
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="4" fill="#10B981"/>'
            for x, y in ((480, 40), (540, 90), (500, 160), (445, 150), (420, 80))
        )
        + _t(480, 15, "Implementation", 12, "#94a3b8")
        + _t(575, 78, "Design", 12, "#94a3b8", "start")
        + _t(540, 196, "Impact", 12, "#94a3b8")
        + _t(420, 196, "Innovation", 12, "#94a3b8")
        + _t(385, 78, "Presentation", 12, "#94a3b8", "end")
    ),
    "trophy": (
        '<path d="M430 50 H530 V104 Q530 152 480 152 Q430 152 430 104 Z" fill="#FBBF24" fill-opacity="0.12" stroke="#FBBF24" stroke-width="3"/>'
        '<path d="M430 66 H400 Q378 66 378 92 Q378 118 430 120" fill="none" stroke="#FBBF24" stroke-width="3"/>'
        '<path d="M530 66 H560 Q582 66 582 92 Q582 118 530 120" fill="none" stroke="#FBBF24" stroke-width="3"/>'
        '<rect x="466" y="152" width="28" height="26" fill="#FBBF24"/>'
        '<rect x="436" y="178" width="88" height="12" rx="4" fill="#FBBF24"/>'
        '<path d="M480 16 l6 12 l13 2 l-9 9 l2 13 l-12 -6 l-12 6 l2 -13 l-9 -9 l13 -2 z" fill="#00E5FF"/>'
        + _box(90, 60, 220, 44, "Apps for Software Teams", "#00E5FF")
        + _box(90, 120, 220, 44, "Best Agents (rovo)", "#10B981")
        + _box(650, 60, 220, 44, "Best Atlassian MCP", "#10B981")
        + _box(650, 120, 220, 44, "Marketplace (next)", "#FBBF24")
    ),
    "road": (
        '<polyline points="100,170 300,140 500,118 700,80 860,48" fill="none" stroke="url(#g1)" stroke-width="3"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="8" fill="#050912" stroke="#00E5FF" stroke-width="3"/>'
            for x, y in ((100, 170), (300, 140), (500, 118), (700, 80), (860, 48))
        )
        + '<path d="M700 80 V36 L744 48 L700 60" fill="#10B981" fill-opacity="0.25" stroke="#10B981" stroke-width="2"/>'
        + '<path d="M860 48 V10 L904 22 L860 34" fill="#00E5FF" fill-opacity="0.25" stroke="#00E5FF" stroke-width="2"/>'
        + _t(100, 195, "now", 11, "#64748b")
        + _t(300, 165, "Q1 PR/Confluence", 11, "#94a3b8")
        + _t(500, 143, "Q2 Dashboards", 11, "#94a3b8")
        + _t(700, 105, "Q3 Marketplace", 11, "#94a3b8")
        + _t(905, 70, "Q4 Policy", 11, "#94a3b8", "end")
    ),
}


ILLUS_CAPTIONS = {
    "shield": "Figure 1 - One deterministic gate shared by Jira, Rovo and MCP.",
    "pipeline": "Figure 2 - Missing release context is the incident precursor.",
    "surfaces": "Figure 3 - One analyzer powers all three surfaces.",
    "hex": "Figure 4 - Forge trust boundary: no egress, no PII storage.",
    "gauge": "Figure 5 - Readiness scoring with weighted risk flags.",
    "lock": "Figure 6 - Runs on Atlassian: zero egress, zero PII, 3 least scopes.",
    "checks": "Figure 7 - 3/3 tests pass; 0.0034 ms per audit; v2.3.0 live.",
    "radar": "Figure 8 - Coverage across the five judging criteria.",
    "trophy": "Figure 9 - Category and bonus prize targets.",
    "road": "Figure 10 - Roadmap from release gate to marketplace.",
}


def illustration(kind):
    return (
        '<div class="illus">'
        '<svg viewBox="0 0 960 220" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">'
        f'<rect width="960" height="220" rx="14" fill="#050912"/>'
        + _grid()
        + _defs()
        + ILLUS_BODIES[kind]
        + "</svg>"
        f'<div class="illus-cap">{ILLUS_CAPTIONS[kind]}</div>'
        "</div>"
    )


def with_illustrations(pages):
    out = []
    for i, page in enumerate(pages):
        kind = ILLUS_ORDER[i % len(ILLUS_ORDER)]
        pngs = sorted((BASE / "assets").glob(f"illus_p{i + 1:02d}_*.png"))
        if pngs:
            block = (f'<div class="illus"><img class="illus-bg" src="{pngs[-1].as_uri()}" alt=""/>'
                     + illustration(kind).replace('<div class="illus">', "", 1).rsplit("</div>", 1)[0]
                     + "</div>")
        else:
            block = illustration(kind)
        out.append(page.replace('<div class="footer">', block + '<div class="footer">', 1))
    return out


CSS = """
  @page { size: A4 landscape; margin: 0; }
  * { box-sizing: border-box; }
  body { margin: 0; background: #ffffff; color: #0b1220;
         font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.55; }
  .page { width: 297mm; height: 210mm; padding: 14mm 16mm 16mm; position: relative;
          page-break-after: always; overflow: hidden; }
  .page:last-child { page-break-after: auto; }
  .kicker { font-size: 8.5pt; letter-spacing: 2.5px; color: #0891b2; font-weight: 700; text-transform: uppercase; }
  h1 { font-size: 30pt; margin: 4px 0 2px; }
  h1 .accent { color: #0891b2; }
  .tagline { font-size: 11.5pt; color: #475569; margin-bottom: 14px; }
  h2 { font-size: 15pt; color: #0e7490; margin: 10px 0 8px; border-left: 4px solid #0891b2; padding-left: 8px; }
  h3 { font-size: 11pt; margin: 10px 0 4px; color: #0b1220; }
  p { margin: 4px 0 8px; }
  ul, ol { margin: 4px 0 8px 18px; padding: 0; }
  li { margin: 3px 0; }
  table { width: 100%; border-collapse: collapse; margin: 6px 0 10px; font-size: 9.2pt; }
  th { background: #ecfeff; color: #155e75; text-align: left; padding: 6px 8px; border: 1px solid #cffafe; }
  td { padding: 5px 8px; border: 1px solid #e2e8f0; vertical-align: top; }
  code { font-family: Consolas, monospace; background: #f1f5f9; padding: 1px 4px; border-radius: 3px; font-size: 8.8pt; }
  .callout { background: #f0fdfa; border: 1px solid #99f6e4; border-radius: 6px; padding: 9px 11px;
             margin: 10px 0; font-size: 9.8pt; }
  .callout.big { font-size: 11pt; padding: 14px 16px; margin-top: 26px; }
  .cover { padding-top: 16mm; }
  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 6px; }
  .illus { position: absolute; bottom: 15mm; left: 16mm; right: 16mm; height: 50mm; display: flex; flex-direction: column; }
  .illus svg, .illus img { width: 100%; flex: 1 1 auto; object-fit: contain; border-radius: 14px; }
  .illus { position: absolute; }
  .illus .illus-bg { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.18; border-radius: 14px; }
  .illus svg { position: relative; }
  .illus-cap { position: relative; font-size: 8.5pt; color: #64748b; text-align: center; margin-top: 2px; }  .col { min-width: 0; }
  .col h3:first-child { margin-top: 0; }
  .col table { font-size: 8.6pt; }
  .col td, .col th { padding: 4px 6px; }
  .cover-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 18px; }
  .cover-cell { border: 1px solid #e2e8f0; border-left: 4px solid #0891b2; padding: 8px 10px;
                font-size: 9.5pt; background: #f8fafc; }
  .footer { position: absolute; bottom: 10mm; left: 18mm; right: 18mm; display: flex;
            justify-content: space-between; font-size: 8pt; color: #94a3b8;
            border-top: 1px solid #e2e8f0; padding-top: 4px; }
  .num { color: #0891b2; font-weight: 700; }
"""


def main():
    html = (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
        "<title>PHANToM ContextGuard - Technical Whitepaper</title>"
        f"<style>{CSS}</style></head><body>" + "".join(with_illustrations(PAGES)) + "</body></html>"
    )
    HTML_PATH.write_text(html, encoding="utf-8")

    def render(target):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 794, "height": 1123})
            page.goto(HTML_PATH.as_uri(), wait_until="networkidle")
            page.pdf(path=str(target), format="A4", landscape=True, print_background=True,
                     margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
            browser.close()

    targets = [PDF_PATH, PDF_PATH.with_name(PDF_PATH.stem + "_r2.pdf"), PDF_PATH.with_name(PDF_PATH.stem + "_r3.pdf")]
    last = None
    for t in targets:
        try:
            render(t)
            print(f"[OK] PDF: {t} ({t.stat().st_size} bytes)")
            return
        except Exception as exc:
            last = exc
            print(f"[WARN] {t.name} failed: {exc}")
    raise SystemExit(f"PDF render failed: {last}")


if __name__ == "__main__":
    main()

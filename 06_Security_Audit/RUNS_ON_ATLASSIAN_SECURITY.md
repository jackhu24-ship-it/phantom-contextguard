# Security & Runs on Atlassian Audit — PHANToM ContextGuard

## Compliance Posture
- **Runs on Atlassian Eligible**: Verified on `v2.0.0` through `v2.3.0` (`production`).
- **Zero External Egress**: No external API endpoints or `permissions.external` declarations; all computation stays inside Atlassian Forge.
- **Zero Personal Data Storage**: Declared `No` under Personal Data Declaration; stateless per-invocation evaluation.
- **Least-Privilege Scopes**:
  - `read:jira-work`
  - `write:jira-work`
  - `read:confluence-content.summary`
- **Strict CSP Compliance**: Custom UI uses external `styles.css`, bundled `app.js`, and native `<progress>` elements with zero `unsafe-inline` scripts or styles.

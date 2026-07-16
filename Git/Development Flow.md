# Development Flow

## 1. Create the work record

Every production change MUST link to an approved issue, incident, problem, or change record. The record MUST include:

- current and expected behavior;
- acceptance criteria and out-of-scope items;
- affected services, customers, interfaces, and supported versions;
- data classification and privacy impact;
- security and operational risks;
- migration, compatibility, monitoring, and rollback expectations.

Security vulnerabilities MUST use a private reporting channel. Do not create a public issue that exposes exploit details, secrets, customer data, or an unpatched weakness.

## 2. Classify the change

### Standard

A standard change does not alter a trust boundary, authentication, authorization, cryptography, sensitive-data handling, production infrastructure, deployment authority, or externally exposed interface. It requires at least one independent reviewer.

### High-risk

A change is high-risk when it affects one or more of the following:

- authentication, authorization, identity, sessions, API keys, OAuth, SSO, or impersonation;
- secrets, cryptography, TLS, certificates, signing, or key management;
- personal, customer, financial, production, or other sensitive data;
- public endpoints, uploads, archives, templates, parsers, redirects, outbound requests, or command execution;
- database migrations, destructive operations, backups, or recovery;
- CI/CD, release signing, package installation, dependencies, containers, gateways, network rules, or cloud configuration;
- plugins, connectors, MCP tools, AI agents, sandboxing, or code execution;
- a material availability, capacity, concurrency, or multi-service change.

High-risk changes MUST include a lightweight threat model, explicit abuse cases, security-focused tests, rollback steps, and two independent approvals, including an appropriate maintainer or security reviewer.

### Emergency

Emergency changes are limited to active incidents or severe business disruption. They MUST have an incident/change record, named approver, minimal scope, pre-deployment validation proportional to the urgency, rollback instructions, and post-deployment verification. Missing normal controls MUST be recorded and completed through retrospective review within the period defined by the incident process.

## 3. Design before implementation

For standard changes, record design decisions in the issue or pull request. For high-risk or cross-service changes, document:

- assets and data to protect;
- actors and privilege levels;
- entry points and trust boundaries;
- credible misuse and failure scenarios;
- selected controls and residual risk;
- dependency and supplier impact;
- compatibility, migration, deployment order, and rollback.

Inspect every affected repository for cross-service contracts. Integrated authentication flows MUST be tested through the supported gateway when cookies, SSO, routing, or shared identity are gateway-scoped.

## 4. Implement on a short-lived branch

Follow [Branch Management](Branch%20Management.md) and [Engineering Standards](../Engineering/Engineering%20Standards.md).

- Start from the approved and current base branch.
- Make the smallest change that satisfies the acceptance criteria.
- Preserve architecture, API behavior, input semantics, UX, and compatibility unless the requirement explicitly changes them.
- Do not perform opportunistic refactoring, broad renaming, dependency upgrades, or formatting.
- Treat all external input as hostile and all internal identity assertions as untrusted until verified.
- Add tests with the implementation, not after review finds the gap.
- Update operator and user documentation when behavior, configuration, deployment, or recovery changes.

## 5. Validate locally

Run the repository-defined checks. The normal minimum is:

1. formatter and import ordering;
2. lint and static/type checks;
3. secret and security scans;
4. targeted tests for the changed area;
5. the full automated test suite;
6. frontend build and tests when frontend code changes;
7. migration, packaging, container, or deployment validation when affected;
8. manual or integration validation for behavior that automation cannot prove.

Review the final diff line by line after tools finish. Confirm there are no unrelated changes, secrets, production data, debug bypasses, disabled checks, generated local files, or unexplained binary artifacts.

See [Testing and Quality Gates](../Engineering/Testing%20and%20Quality%20Gates.md).

## 6. Open the pull request

Use the pull request template. The author MUST provide:

- linked issue and concise change summary;
- risk classification and threat model where required;
- affected components and interfaces;
- security, privacy, dependency, and data impact;
- exact validation performed and results;
- screenshots or sanitized evidence where relevant;
- migration, deployment, monitoring, and rollback instructions;
- known limitations, residual risks, and follow-up issues.

Draft pull requests MAY be used for early feedback but MUST NOT be treated as approval evidence.

## 7. Review and approval

Reviewers MUST verify the code and evidence, not only the description. At minimum, review:

- requirement and scope match;
- authentication, authorization, validation, error handling, and logging;
- data handling and secret exposure;
- dependency and supply-chain changes;
- test adequacy, including negative cases;
- migrations, compatibility, deployment order, and rollback;
- documentation and operational observability.

The author MUST respond to each actionable comment. Material updates invalidate earlier approvals unless the platform re-evaluates them automatically. Review conversations MUST be resolved only after the concern is addressed, rejected with evidence, or moved to an approved follow-up.

## 8. Merge

Merge only when:

- required approvals are present and current;
- all required checks pass on the reviewed commit;
- conflicts are resolved and the base is sufficiently current;
- security exceptions and residual risks have named approval;
- release, migration, and rollback notes are complete.

Do not merge with skipped, cancelled, stale, or manually overridden checks unless the documented exception or emergency process applies.

## 9. Release and deploy

Follow [Release and Version Management](../Version%20Management/Release%20New%20Version.md). Deploy the exact approved artifact, verify health and key business behavior, monitor for regressions, and record the result. A successful command or HTTP response alone is not sufficient evidence when output content or downstream state is the acceptance criterion.

## 10. Learn and improve

Defects that escape to production, security incidents, failed releases, recurring flaky tests, and control bypasses MUST produce an appropriate corrective action. Record the root cause, why existing controls did not prevent or detect it, the remediation owner and due date, and how recurrence will be tested.

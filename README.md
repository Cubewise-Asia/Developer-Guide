# Cubewise Asia Developer Guide

| Attribute | Value |
|---|---|
| Status | Mandatory engineering standard |
| Owner | Cubewise Asia Engineering |
| Security co-owner | Cubewise Asia ISMS owner |
| Review frequency | At least annually and after a material incident, audit finding, technology change, or change to an applicable requirement |

## Purpose

This guide defines the minimum engineering, security, quality, and release controls for software developed or maintained by Cubewise Asia. It is intended to make changes reviewable, reproducible, reversible, and supported by evidence.

The guide is aligned with the software-development aspects of [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) and its [2024 climate-action amendment](https://www.iso.org/standard/88435.html). It supports the Cubewise Asia Information Security Management System (ISMS); it does not, by itself, establish conformity or certification. Organizational risk assessment, the Statement of Applicability, policies, training, supplier management, incident management, internal audit, and management review remain required outside this repository.

## Applicability and precedence

This guide applies to:

- employees, contractors, reviewers, release owners, and maintainers;
- source code, configuration, infrastructure, build scripts, data migrations, tests, documentation, and deployment artifacts;
- internally developed, customer-specific, open-source, and externally maintained components under Cubewise Asia control;
- human-authored and AI-assisted changes.

The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** are normative.

Applicable law, contracts, customer requirements, and approved ISMS policies take precedence. Repository-level instructions MAY add stricter or more specific controls, commands, and approval requirements, but MUST NOT silently weaken this baseline. Conflicts MUST be escalated to the repository maintainer and ISMS owner before work continues.

## Non-negotiable controls

Every change MUST satisfy all applicable controls below:

1. Start from an approved issue, incident, or change record with acceptance criteria.
2. Classify the change risk before implementation and record security, privacy, and operational impact.
3. Work on a short-lived branch; do not commit directly to a protected integration, release, or production branch.
4. Keep the change minimal and preserve existing behavior unless the approved requirement changes it.
5. Never commit secrets, credentials, tokens, private keys, customer data, production data, or unredacted security evidence.
6. Enforce authentication and authorization on the server side, use least privilege, and fail closed.
7. Add or update tests for changed behavior, including negative and abuse cases where relevant.
8. Run repository-defined formatting, linting, type checks, security checks, builds, migrations, and tests before review.
9. Use a pull request with independent review. The author MUST NOT be the sole approver.
10. Record validation evidence, deployment impact, and rollback steps in the pull request or linked change record.
11. Release only from an approved commit and preserve traceability from issue to commit, pull request, artifact, deployment, and rollback decision.
12. Report suspected security incidents immediately through a private approved channel. Do not investigate in a way that destroys evidence or broadens exposure.

Exceptions MUST be explicit, risk-assessed, time-bound, approved by the accountable engineering owner and ISMS owner, and accompanied by compensating controls and an expiry or remediation issue. Schedule pressure is not an exception.

## Roles and segregation of duties

| Role | Minimum responsibility |
|---|---|
| Requester / Product Owner | Define the business need, acceptance criteria, data sensitivity, and priority. |
| Developer | Assess risk, implement the smallest safe change, test it, document evidence, and disclose limitations. |
| Reviewer | Independently verify correctness, security, test adequacy, scope, and rollback safety. |
| Maintainer | Enforce repository controls, branch protection, required checks, ownership, and merge policy. |
| Security / ISMS Owner | Approve security exceptions, guide incident handling, and maintain ISMS control applicability. |
| Release Owner | Verify release evidence, artifact provenance, approvals, deployment readiness, and rollback capability. |

One person MAY hold more than one role for low-risk work, but no author may independently approve and release a security-sensitive or high-risk change. Emergency access and emergency merges require retrospective independent review.

## Standard workflow

1. Create or confirm the issue and acceptance criteria.
2. Classify the change as standard, high-risk, or emergency.
3. Identify affected assets, data, trust boundaries, dependencies, and rollback constraints.
4. Create a branch from the repository's approved base.
5. Implement a focused change using the repository's established architecture and tools.
6. Run local checks and inspect the final diff for secrets, unrelated changes, and generated artifacts.
7. Open a pull request using the repository template and attach reproducible evidence.
8. Resolve review findings and rerun affected checks after every material update.
9. Merge only when approvals and required checks are current and successful.
10. Release and deploy through the approved process, verify the result, and retain evidence.

See [Development Flow](Git/Development%20Flow.md) for the complete lifecycle.

## Guide index

### Git and change management

- [Branch Management](Git/Branch%20Management.md)
- [Commit Messages](Git/Commit%20Messages.md)
- [Development Flow](Git/Development%20Flow.md)

### Engineering quality

- [Engineering Standards](Engineering/Engineering%20Standards.md)
- [Testing and Quality Gates](Engineering/Testing%20and%20Quality%20Gates.md)

### Security and data protection

- [Secure Development Standard](Security/Secure%20Development%20Standard.md)
- [Secrets and Data Handling](Security/Secrets%20and%20Data%20Handling.md)
- [Security Reporting](SECURITY.md)

### Release and compliance

- [Release and Version Management](Version%20Management/Release%20New%20Version.md)
- [ISO/IEC 27001 Control Mapping](Compliance/ISO%20IEC%2027001%20Mapping.md)

## Repository-specific baseline

The following Cubewise Asia repositories informed this guide:

- [cubewise_distro](https://github.com/Cubewise-Asia/cubewise_distro): a <code>dev</code>-based workflow, Python 3.12 and Node 22 targets, YAPF/isort/pre-commit checks, TypeScript checks, unit tests, secret detection, and versioned release branches.
- [olap_extend](https://github.com/Cubewise-Asia/olap_extend): a <code>dev</code>-based workflow, frontend builds, isolated Python test suites, and dedicated security regression coverage for authentication, authorization, sessions, OAuth, supply-chain inputs, sandboxing, and secret scanning.
- [fastapi_template](https://github.com/Cubewise-Asia/fastapi_template): the baseline Python service layout, editable development installation, <code>pyproject.toml</code> configuration, YAPF/isort/pre-commit, external configuration, and packaging conventions.

These repositories are implementation references, not evidence that every historical implementation satisfies every control in this guide. Repository-specific commands and architecture remain authoritative for that repository.

## Required evidence

Git history, pull requests, reviews, required-check results, release records, risk acceptances, and incident records are controlled records. They MUST be accurate, access-controlled, retained according to the approved retention policy, and never fabricated or edited to hide a failure.

At minimum, a pull request MUST preserve:

- the linked issue or change record;
- the risk classification and security/privacy assessment;
- the reviewed diff and reviewer identity;
- commands or jobs run and their results;
- migration, deployment, monitoring, and rollback notes where applicable;
- accepted exceptions, residual risks, and follow-up issues.

## Maintaining this guide

Changes to mandatory controls require an issue, impact assessment, independent Engineering review, and ISMS-owner review. Control-removal changes MUST explain the risk, replacement control, affected repositories, and transition plan. Editorial corrections MAY use the standard documentation workflow.

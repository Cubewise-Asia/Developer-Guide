# Release and Version Management

## Objectives

A release MUST be identifiable, reproducible, approved, tested, recoverable, and traceable to its source, dependencies, build, deployment, and change records.

## Versioning

Use Semantic Versioning unless the product has an approved alternative:

~~~text
MAJOR.MINOR.PATCH
~~~

- **MAJOR** — an incompatible public contract, data, deployment, or support change;
- **MINOR** — backward-compatible functionality;
- **PATCH** — backward-compatible defect or security correction.

Pre-release identifiers such as <code>-rc.1</code> MAY be used for release candidates. Build metadata MUST NOT be used as a substitute for source and artifact provenance.

Version changes MUST follow behavior and compatibility impact. Do not increment a minor version merely because a patch count reached an arbitrary threshold.

## Version sources

Each repository MUST identify its authoritative version source and every derived location. Depending on the product, these may include:

- <code>file_version_info.txt</code> fields such as <code>filevers</code>, <code>prodvers</code>, <code>FileVersion</code>, and <code>ProductVersion</code>;
- API or runtime constants;
- Python or Node package metadata;
- installer, container, chart, and release metadata;
- user-visible About or version endpoints.

The release check MUST verify that all required locations agree. Prefer generating derived values from one authoritative source rather than manually maintaining duplicates.

## Release branches and tags

Follow the repository's established convention. Cubewise Asia product repositories commonly integrate through <code>dev</code>, stabilize on a version branch such as <code>V5.1.0</code>, and promote to <code>main</code> or <code>master</code>.

- Create the release branch from the approved integration commit.
- Limit release-branch changes to approved release fixes, version metadata, release notes, and packaging.
- Apply release fixes back to <code>dev</code> and other affected maintained branches.
- Create an annotated tag such as <code>v5.1.0</code> on the exact approved release commit.
- Sign tags and artifacts when the organizational signing policy or customer requirement applies.
- Never move or reuse a published release tag. Correct it with a new version.

## Release readiness record

Before building, the release owner MUST confirm:

- approved scope and linked issues/pull requests;
- supported platforms, upgrade paths, and affected customers;
- security/privacy review and unresolved vulnerability disposition;
- successful required checks on the release commit;
- migration rehearsal and backup/recovery readiness where applicable;
- dependency lock, license review, vulnerability scan, and software bill of materials where required;
- release notes, operator instructions, compatibility notes, and known limitations;
- deployment order, monitoring, rollback trigger, and rollback/forward-fix procedure;
- named approvers and separation of build/deploy authority appropriate to risk.

Known failed checks, unpatched vulnerabilities, or incomplete acceptance criteria require an explicit recorded risk decision. The release record MUST NOT present a partial validation as a pass.

## Build and artifact controls

- Build from a clean checkout of the approved tagged commit.
- Use reviewed build definitions, locked dependencies, approved registries, and a controlled builder.
- Prefer CI-produced immutable artifacts. Do not rebuild different content for later environments.
- Prevent untrusted pull-request code from accessing release credentials or signing material.
- Capture source SHA, version, timestamp, builder/workflow identity, toolchain, dependency resolution, artifact name, size, and cryptographic checksum.
- Scan relevant artifacts for malware, secrets, vulnerable components, and prohibited files.
- Validate that packages, installers, containers, static bundles, and API/UI version outputs contain the expected version.
- Store artifacts in an approved access-controlled repository with retention and immutability appropriate to the product.

For an approved offline or workstation build, record the exception and reproduce the same evidence, including the clean source status and independent checksum verification.

## Release validation

Validate the exact packaged artifact in a release-like environment:

1. clean install and supported upgrade;
2. configuration migration and security-critical startup validation;
3. health/readiness and version endpoints;
4. authentication, authorization, and critical user journeys;
5. database migration and application compatibility;
6. external integration and gateway behavior where applicable;
7. logs, metrics, alerts, backup, recovery, and operational procedures;
8. artifact content, generated files, or downstream state required by acceptance criteria;
9. rollback or forward-fix procedure.

Use synthetic or approved non-production data. Sanitize evidence before attaching it to a release record.

## Release notes

Release notes MUST include:

- version and release date;
- user-visible features and fixes;
- security fixes using disclosure-approved wording;
- breaking changes and deprecations;
- configuration, migration, deployment, and rollback actions;
- compatibility and supported-version changes;
- known issues and material residual risks;
- checksums or artifact-verification instructions when distributed directly.

Do not disclose an exploitable weakness before coordinated disclosure approval.

## Deployment

- Deploy the exact approved artifact through the approved identity and environment path.
- Require explicit production approval and record the actor, environment, artifact digest, start/end time, and result.
- Back up affected state before an irreversible migration.
- Execute documented post-deployment health, security, and business checks.
- Monitor the defined error, latency, capacity, security, and business indicators for the planned observation period.
- Stop or roll back when a documented threshold is crossed; do not continue solely to protect the schedule.

## Rollback and recovery

Every material release MUST define:

- the decision owner and trigger;
- last known good artifact and configuration;
- data and schema compatibility constraints;
- backup and restore location and verification;
- commands or automation to revert;
- validation after rollback;
- communication and evidence requirements.

When database or data changes cannot safely roll back, document and test a forward-fix or restore strategy before release.

## Hotfixes

Hotfixes follow the emergency flow in [Development Flow](../Git/Development%20Flow.md):

1. create the incident/change record and identify affected supported versions;
2. branch from the affected production tag or protected branch;
3. implement the smallest safe correction and regression test;
4. obtain the required emergency approval and run proportionate checks;
5. build, verify, deploy, and monitor a new patch version;
6. merge or cherry-pick the fix back to all affected maintained branches through reviewed pull requests;
7. complete retrospective review and corrective actions.

## Retirement

End-of-life decisions MUST define customer communication, support dates, dependency and vulnerability handling, data export/return, secure deletion, credential revocation, DNS/certificate cleanup, artifact retention, and archival ownership.

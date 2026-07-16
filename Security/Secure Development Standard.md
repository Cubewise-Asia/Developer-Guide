# Secure Development Standard

## Security objectives

Software MUST preserve the confidentiality, integrity, availability, authenticity, accountability, and privacy of information according to its approved risk assessment. Security is part of design, implementation, testing, review, release, operation, and retirement.

This standard defines minimum engineering controls. The organization's risk assessment and Statement of Applicability determine which ISO/IEC 27001 controls apply and whether stronger controls are required.

## Security requirements and threat modeling

Every issue MUST consider security and privacy impact. High-risk changes require a lightweight threat model that records:

- protected assets and data classification;
- actors, identities, roles, tenants, and privileges;
- entry points, trust boundaries, data flows, and external dependencies;
- credible misuse, tampering, disclosure, denial-of-service, and privilege-escalation scenarios;
- preventive, detective, and recovery controls;
- residual risk, owner, and approval.

Reuse the system's established security architecture. A new authentication mode, cryptographic scheme, trust boundary, external execution path, or security bypass requires an architecture/security review before implementation.

## Authentication, sessions, and authorization

- Use an approved centralized identity mechanism. Do not build custom password storage, token formats, or authentication protocols when an approved implementation exists.
- Store passwords only with an approved adaptive password-hashing algorithm and parameters. Never store or log plaintext or reversibly encrypted passwords.
- Enforce authorization server-side for the action and resource on every request and tool call.
- Deny by default. A permission lookup, identity provider, policy engine, or dependency failure MUST fail closed.
- Prevent horizontal and vertical privilege escalation, cross-user access, cross-tenant access, and mass assignment.
- Use least privilege for users, service identities, CI tokens, database accounts, containers, and external integrations.
- Protect session and refresh tokens with appropriate expiry, rotation, revocation, replay detection, audience/issuer checks, and identity binding.
- Use secure, HTTP-only cookies and an appropriate SameSite policy when HTTPS is enabled. Do not let login, refresh, logout, or sibling services disagree on cookie scope or security attributes.
- Protect state-changing browser requests against CSRF. CORS is not a CSRF control and MUST use explicit approved origins.
- Require stronger authentication and explicit audit for privileged or destructive operations where the risk assessment requires it.
- Compare authentication secrets using an approved constant-time method where relevant.

## Input validation and output safety

- Define an allowlist-based schema at each trust boundary. Validate type, length, range, format, encoding, multiplicity, and relationships.
- Reject malformed, ambiguous, duplicate, unexpected, or oversized input. Do not silently coerce security-relevant values.
- Use parameterized database access. Never construct queries by concatenating untrusted input.
- Do not pass untrusted values to a shell. Use argument arrays, strict allowlists, a minimal environment, an unprivileged identity, resource limits, and timeouts when a subprocess is necessary.
- Encode output for its destination. Use framework-safe HTML rendering and sanitize only with an approved library when rich HTML is required.
- Prevent formula injection when exporting untrusted values to CSV or spreadsheets.
- Return safe client errors. Keep stack traces, internal paths, queries, credentials, and implementation details out of responses.

## URLs, redirects, and outbound requests

- Validate protocol, host, port, path, and resolved destination for outbound requests.
- Use explicit allowlists for OAuth redirects, callbacks, webhooks, proxy targets, and administrative integrations.
- Block loopback, link-local, private, metadata-service, and otherwise prohibited destinations unless the documented feature explicitly requires and authorizes them.
- Revalidate destinations after redirects and DNS resolution where SSRF risk exists.
- Apply connection and read timeouts, response size limits, redirect limits, and bounded retries.
- Do not place secrets in URLs because URLs may be retained in logs, browser history, referrers, and proxies.

## Files, archives, and generated documents

- Treat filenames, paths, MIME types, extensions, document metadata, templates, and archive entries as untrusted.
- Generate server-side storage names and keep uploads outside executable or web-served locations unless explicitly required.
- Prevent absolute paths, traversal, symlinks/hardlinks, device files, overwrite, extension confusion, and case-collision attacks.
- Limit compressed and expanded size, file count, nesting, dimensions, execution time, and memory use.
- Validate content using an approved parser; a client-supplied MIME type or extension is not proof.
- Write through a temporary location and atomically move only after complete validation. Clean up on error and cancellation.
- Scan uploads and third-party artifacts for malware where the risk assessment requires it.
- Validate generated Office, PDF, image, and archive content, not only file existence.

## Data protection

- Collect and retain only data required for the approved purpose.
- Apply classification, masking, minimization, retention, deletion, and transfer rules from [Secrets and Data Handling](Secrets%20and%20Data%20Handling.md).
- Enforce tenant and record-level access in queries, exports, caches, queues, and background work.
- Encrypt sensitive data in transit and at rest according to the organizational cryptography standard and risk assessment.
- Do not copy production or customer data into development, tests, screenshots, prompts, logs, or tickets without explicit approval and effective sanitization.
- Design deletion so replicas, caches, indexes, exports, temporary files, and backups are handled according to retention requirements.

## Cryptography and TLS

- Use approved, maintained libraries and platform services. Do not invent algorithms, protocols, key derivation, signing, or random-number generation.
- Keys and certificates MUST have documented ownership, purpose, environment, access, rotation, expiry, revocation, backup/recovery, and destruction.
- Use cryptographically secure random generation for tokens, keys, nonces, and security identifiers.
- Verify TLS certificates and hostnames. Disabling verification MUST NOT be a production default and requires a time-bound, documented non-production exception.
- Do not downgrade to plaintext or weak algorithms when secure configuration is missing. Fail closed with an actionable, non-sensitive error.
- Keep signing and encryption keys separate by purpose and environment.

## Logging, monitoring, and errors

Log security-relevant events needed for detection and investigation, including authentication outcomes, authorization denials, privileged changes, security configuration changes, key lifecycle events, and administrative data export or deletion.

Logs MUST:

- use synchronized timestamps and a safe correlation identifier;
- identify the event and outcome without recording secrets or excessive personal data;
- be access-controlled, integrity-protected, retained, and monitored according to policy;
- distinguish expected client errors from security events and unexpected server failures;
- avoid passwords, tokens, API keys, cookies, authorization headers, private keys, full connection strings, sensitive payloads, and unredacted customer data.

Do not catch broad exceptions and report success. Ensure failed security checks and partial operations cannot leave an unsafe state. Alerting MUST avoid creating a second leak through email, chat, or third-party monitoring.

## Capacity, resilience, and concurrency

- Bound request bodies, queries, pagination, queues, threads, processes, browsers, retries, timeouts, and generated output.
- Apply rate limits and quotas appropriate to identity, tenant, operation cost, and abuse risk.
- Make retries safe with idempotency or duplicate detection where a repeated operation can create harm.
- Release resources on timeout, cancellation, disconnect, exception, and shutdown.
- Design critical services with backup, recovery, and redundancy consistent with recovery objectives.
- Test degradation and recovery, not only the happy path.

## Dependencies and software supply chain

Before adding or updating a dependency, package, container image, CI action, plugin, connector, wheel, browser, or binary:

1. verify the official source, maintainer, integrity, version, and license;
2. assess necessity, maintenance activity, known vulnerabilities, transitive dependencies, and install/build behavior;
3. pin through the repository's lock or constraints mechanism;
4. review unexpected changes in the lockfile and generated metadata;
5. run vulnerability, license, and secret scans appropriate to the artifact;
6. record approval and remediation for unresolved material risk.

Use approved registries and indexes. Do not install from unreviewed forks, personal repositories, arbitrary URLs, or ambiguous package names. Prevent dependency confusion through scoped names, index configuration, and internal package controls.

Maintainers MUST monitor relevant vendor advisories and threat intelligence, triage vulnerabilities based on exploitability and business exposure, and track remediation or risk acceptance. Critical fixes follow the incident and emergency-change process.

Release artifacts SHOULD include a software bill of materials when required by product policy, customer contract, or risk assessment. Preserve source commit, build environment, dependency resolution, checksums, and signing/provenance data.

## CI/CD and deployment security

- CI and deployment identities MUST use least privilege, short-lived credentials where supported, and separate permissions by environment.
- Untrusted pull-request code MUST NOT gain access to protected secrets or production deployment authority.
- Protect workflow files, build definitions, release scripts, and branch/ruleset configuration as security-sensitive code.
- Use reviewed and pinned build tools, actions, images, and runners.
- Build releases from an approved clean commit. Do not release uncommitted local changes.
- Separate development, test, staging, and production data, credentials, networks, and approval paths.
- Promote the same immutable artifact across environments rather than rebuilding different content for production.
- Require explicit approval for production deployment and destructive operations.
- Record who deployed what artifact, when, where, with which result and rollback decision.
- Verify a deployment through health, security, and critical business behavior; do not rely solely on process startup.

If an offline or workstation build is unavoidable, the release record MUST capture the approved exception, clean source SHA, builder identity, tool versions, commands, dependency source, artifact hashes, malware scan, and independent verification.

## Plugins, connectors, MCP tools, and executable extensions

- Treat third-party and user-supplied extensions as untrusted code.
- Validate manifest, provenance, signature/hash, compatibility, declared permissions, dependency set, file layout, and entry point before installation.
- Run with the minimum filesystem, network, process, environment, identity, and tool permissions.
- Enforce authorization at tool invocation time, not only during discovery or UI filtering.
- Pass an allowlisted environment and prevent inherited secrets.
- Bound execution time, output, process count, memory, CPU, and descendant processes; terminate the full process tree on timeout.
- Prevent path traversal, symlink escape, unsafe archive extraction, and replacement races during installation.
- Log installation and execution outcomes without recording inputs or outputs that contain sensitive data.

## AI and LLM features

- Classify prompts, retrieved context, tool input/output, conversation history, model logs, and embeddings as application data.
- Send data only to approved providers, models, regions, and accounts under the required contract and retention terms.
- Minimize and redact context; never place secrets in prompts or tool descriptions.
- Treat model output as untrusted input. Validate schemas, permissions, destinations, commands, paths, queries, and side effects before use.
- Require user confirmation or policy approval for destructive, privileged, external-message, financial, or data-export actions.
- Defend against prompt injection by separating instructions from data and enforcing authorization outside the model.
- Provide timeouts, rate/cost limits, auditability, safe failure, and a way to disable model/tool access.

## Vulnerability and incident handling

Follow [Security Reporting](../SECURITY.md). Developers MUST NOT:

- open a public issue for an unpatched vulnerability;
- include exploit detail or sensitive evidence in commit messages or public pull requests;
- delay reporting while attempting a complete investigation;
- delete or rewrite evidence without incident-owner approval;
- treat removal from Git history as a substitute for secret rotation or incident assessment.

After containment, add regression coverage and update threat models, standards, monitoring, or training when the root cause shows a control gap.

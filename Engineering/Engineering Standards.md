# Engineering Standards

## General rules

- Follow the repository's architecture, supported runtimes, formatter, linter, type checker, and dependency manager.
- Prefer explicit, readable, testable code over clever abstractions.
- Keep changes small and reversible. Do not refactor unrelated code.
- Make invalid states difficult to represent and validate untrusted data at the boundary.
- Preserve existing accepted input, output, errors, UX, debug behavior, and compatibility unless an approved requirement changes them.
- Use clear domain names. Avoid vague helpers, broad utility modules, and abstractions used only once.
- Treat warnings from compilers, linters, tests, migrations, and packaging as defects unless the repository records an approved baseline exception.

## Repository contract

Each repository MUST document:

- supported operating systems and runtime versions;
- setup and dependency installation;
- configuration templates and secret sources;
- local run, format, lint, type-check, test, build, and packaging commands;
- database and migration workflow;
- architecture and ownership boundaries;
- release and rollback process;
- known external services needed for integration testing.

Commands in repository documentation take precedence over generic examples in this guide. A repository MUST keep its CI commands consistent with its documented local commands.

## Python

Cubewise Asia's current service baseline is Python 3.12 where the repository declares that target. Do not change a repository's supported Python version as part of unrelated work.

### Style and structure

- Use the configured YAPF, isort, lint, and type-check settings; do not apply personal formatting preferences.
- Use four-space indentation and the line length configured by the repository.
- Organize imports in standard-library, third-party, and local groups through the configured import sorter.
- Use <code>snake_case</code> for modules, functions, methods, and variables; <code>CapWords</code> for classes and exceptions; and <code>UPPER_CASE</code> for constants.
- Avoid wildcard imports, mutable default arguments, hidden global state, and broad <code>except Exception</code> handlers that convert failure into success.
- Use context managers for files, connections, locks, temporary resources, and other owned resources.
- Keep route/controller code thin. Put domain logic in the repository's established service or domain layer.

### Types and contracts

- Type API, storage, service, and serialization boundaries explicitly.
- Avoid <code>Any</code>, unchecked casts, and unvalidated dictionaries at trust boundaries.
- Use the repository's established request/response schema library for external payloads.
- Do not silently trim, coerce, normalize, or default user input unless the contract explicitly requires it.
- Return explicit errors for invalid or failed operations; do not leak stack traces or sensitive internal detail to clients.

### Async, concurrency, and resources

- Do not block an async event loop with synchronous network, file, database, subprocess, or CPU-heavy work.
- Bound concurrency, queues, retries, timeouts, payload sizes, and resource use.
- Clean up tasks, processes, browser sessions, files, database sessions, and locks on success, failure, cancellation, and timeout.
- Add regression tests for race conditions, cancellation, replay, duplicate requests, and partial failure where relevant.

## TypeScript and React

Repositories with frontend code currently target the repository-declared Node version, commonly Node 22, and MUST use the committed lockfile with deterministic installation such as <code>npm ci</code> in CI.

- Keep strict types at API, component, state, and storage boundaries.
- Avoid <code>any</code>, non-null assertions, and unsafe casts unless the reason is documented and tested.
- Do not duplicate derived state. Use effects only for genuine external side effects or async coordination.
- Include correct effect dependencies, cleanup subscriptions, and prevent stale async responses from overwriting current state.
- Verify loading, error, empty, disabled, timeout, retry, and unauthorized states.
- Keep client validation consistent with server validation, but never rely on client validation for security.
- Encode untrusted output using framework-safe rendering. Do not introduce unsafe HTML rendering without sanitization and security review.
- Preserve accessibility, keyboard behavior, and established UI copy unless the requirement changes them.

## APIs and services

- Define and validate request, response, error, pagination, authentication, authorization, rate, and idempotency contracts.
- Use appropriate HTTP status codes and avoid using <code>200</code> for a failed operation.
- Authorize the requested action and resource, not only the route.
- Apply size limits, timeouts, bounded pagination, and rate controls to externally reachable expensive operations.
- Propagate a safe correlation identifier across services. Do not use tokens, email addresses, or sensitive identifiers as correlation IDs.
- Version or provide a compatibility plan for breaking contracts.
- For gateway-scoped SSO, cookies, or routing, validate the integrated flow through the gateway rather than only through internal ports.

## Persistence and migrations

- Prefer additive, backward-compatible migrations that support rolling deployment and rollback.
- Review data type, nullability, default, index, uniqueness, foreign-key, and retention effects.
- Do not combine destructive data removal with the first release that stops reading the data.
- Make migrations deterministic, bounded, restartable where practical, and safe for the expected production volume.
- Back up or otherwise protect affected data before an irreversible change.
- Ensure migration history has a single expected head where the migration tool requires it.
- Test upgrade, application compatibility, failure recovery, and downgrade or forward-fix procedures.

## Configuration

- Commit safe example configuration, never live configuration or credentials.
- Keep environment-specific configuration outside the artifact when the platform supports it.
- Validate configuration on startup and fail closed for missing security-critical values or known insecure defaults.
- Document each setting's purpose, type, default, sensitivity, valid range, and restart impact.
- Production security settings MUST NOT default to a development bypass.

## Dependencies

- Add a dependency only when the requirement cannot be met safely with the existing stack or standard library.
- Record the purpose, owner, version constraint, license, source, transitive risk, and maintenance posture.
- Use the repository's lock or constraints mechanism and deterministic installation.
- Remove unused dependencies and do not import packages from untrusted indexes or arbitrary URLs.
- Follow the vulnerability and supply-chain requirements in the [Secure Development Standard](../Security/Secure%20Development%20Standard.md).

## Documentation

Documentation is part of the change. Update it when setup, configuration, API behavior, security assumptions, support boundaries, deployment, recovery, or operator action changes.

- Use English for repository engineering documentation unless a customer deliverable requires another language.
- Keep examples runnable, safe, and free of secrets and production data.
- Mark assumptions, limitations, destructive steps, and environment-specific deviations explicitly.
- Link to the source of truth instead of duplicating volatile values.
- Do not describe a control as implemented unless code, configuration, tests, and operational ownership support the claim.

## AI-assisted development

- Use only organization-approved AI services and accounts for company work.
- Do not submit secrets, customer data, personal data, private keys, production logs, confidential contracts, or restricted source code to an unapproved service.
- The developer remains accountable for correctness, security, licensing, attribution, tests, and review.
- Inspect generated dependencies, commands, links, licenses, and code; never assume generated output is safe or current.
- AI-generated changes follow the same issue, branch, review, testing, and evidence requirements as human-authored changes.

# Testing and Quality Gates

## Principle

Reasoning, screenshots, a successful command exit, or an HTTP status alone are not proof of correct behavior. Validation MUST demonstrate the acceptance criteria and important failure modes with reproducible evidence.

## Test layers

| Layer | Purpose | Typical evidence |
|---|---|---|
| Unit | Domain behavior and edge cases in isolation | Deterministic tests with focused assertions. |
| Component / service | Boundaries such as database, files, queues, auth, and external adapters | Test database, fakes, contract fixtures, or controlled local services. |
| API / contract | Request and response shape, status, authn/authz, validation, compatibility | Client tests and schema assertions. |
| Integration | Real interaction between owned components | Controlled environment results with sanitized logs. |
| End-to-end | Critical user and operator journeys | Gateway-based tests and artifact/content validation. |
| Security | Abuse cases and control enforcement | Negative tests, scanners, and focused regression suites. |
| Release smoke | Exact packaged artifact in a release-like environment | Version, health, critical flow, migration, and rollback evidence. |

Tests SHOULD be isolated from real customer and production systems. Live integration tests MUST be opt-in, use approved non-production accounts and data, have bounded timeouts and cleanup, and never place credentials in the repository or test output.

## Change-based minimums

| Change | Minimum additional validation |
|---|---|
| Bug fix | A regression test that fails before the fix and passes after it. |
| New behavior | Positive, negative, boundary, permission, and error-path tests. |
| Authentication or session | Missing, invalid, expired, replayed, rotated, revoked, cross-user, and logout cases. |
| Authorization | Allowed and denied actors at both route and resource level; fail-closed dependency failure. |
| Input or parser | Empty, whitespace, malformed, oversized, duplicate, traversal, injection, encoding, and unexpected-type cases. |
| Database migration | Upgrade, compatibility, partial failure, realistic volume, and rollback or forward-fix. |
| Concurrency or subprocess | Timeout, cancellation, process cleanup, resource cap, partial failure, and duplicate/replay cases. |
| Dependency or build | Lockfile/constraints change, clean install, license review, vulnerability scan, build, and package smoke. |
| Frontend | Type check, lint, component tests, build, and loading/error/empty/disabled/unauthorized states. |
| Release or packaging | Build from clean source, artifact version, checksum/provenance, install/upgrade, critical smoke, and rollback. |
| Documentation only | Pre-commit, internal-link validation, rendered structure review, and command/example review. |

## Local quality gate

Run repository-specific commands. Common Cubewise Asia examples include:

~~~bash
pre-commit run --all-files
python -m pytest
npm ci --prefix frontend
npm run tsc --prefix frontend
npm run lint --prefix frontend
npm test --prefix frontend
npm run build --prefix frontend
~~~

The repository MAY use different commands, but the control outcomes remain required. Install dependencies in an isolated environment and use the repository-declared runtime versions.

If a formatter changes files, review and keep only in-scope changes, then rerun the complete quality gate until a second run is clean. Do not bypass a hook or change a test merely to obtain a green result.

## CI requirements

CI for an active product repository MUST:

- run on pull requests to protected branches;
- use least-privilege workflow permissions;
- install from committed lock or constraints files;
- run formatting/lint/static checks, tests, and builds relevant to the change;
- run secret and dependency/security scans appropriate to the stack;
- isolate jobs or test processes when shared state or module mocking can contaminate results;
- use bounded timeouts for jobs, external calls, browsers, and subprocesses;
- avoid exposing secrets to forked or untrusted pull requests;
- retain useful, access-controlled evidence without logging sensitive data;
- prevent deployment when required checks are skipped, cancelled, stale, or failed.

Third-party CI actions MUST use reviewed, pinned versions; immutable commit pins are preferred for high-risk pipelines. Updates to CI actions are dependency changes and require review.

## Security test baseline

Add applicable automated cases for:

- authentication, authorization, privilege escalation, identity binding, and tenant isolation;
- CSRF, XSS, injection, SSRF, open redirects, path traversal, archive extraction, and unsafe deserialization;
- secure cookies, token rotation/replay, logout revocation, OAuth state/PKCE, and redirect allowlists;
- secret scanning, unsafe logs, sensitive error messages, and insecure default configuration;
- dependency, wheel/package, plugin, connector, and artifact validation;
- file size/count limits, decompression bombs, symlinks, executable content, and atomic writes;
- subprocess isolation, environment allowlists, timeouts, process trees, and cleanup;
- rate limits, pagination bounds, capacity limits, and fail-closed behavior;
- encryption, key configuration, TLS verification, and prohibited fallback behavior.

Tests MUST target the real control path where practical. A test that mocks away the authorization, parser, or security control it intends to validate is not sufficient.

## Coverage and test quality

Coverage is an indicator, not an objective by itself. Changed critical logic SHOULD have branch coverage for meaningful decisions. Do not add assertions that merely execute lines without validating outcomes.

Tests MUST be:

- deterministic and independent of execution order;
- explicit about expected behavior and failure;
- bounded in runtime and resources;
- free of production secrets and customer data;
- responsible for cleanup;
- named by behavior, not implementation detail.

Skipped and quarantined tests require a linked issue, owner, reason, risk, and expiry. Flaky tests are defects; do not normalize rerunning CI until it passes.

## Manual and live validation

When automation cannot prove behavior:

1. document the environment and sanitized preconditions;
2. execute a repeatable procedure;
3. validate the resulting content and state, not only the response status;
4. capture sanitized evidence and correlate it to the commit or artifact;
5. clean up accounts, data, files, and configuration;
6. record limitations and residual risk.

Cross-service authentication, cookies, SSO, and routing MUST be tested through the supported gateway unless the objective is specifically to test an internal port.

## Baseline failures

An unrelated existing failure does not authorize a new failure. Record the exact command, failing test/check, relevant output, comparison with the approved baseline, and why the change does not contribute to it. Link the owning issue. A required check remains blocking unless the maintainer and risk owner approve a time-bound exception.

## Evidence in the pull request

Provide:

- commands and CI jobs run;
- pass/fail/skip counts and relevant versions;
- sanitized integration or manual results;
- generated artifact validation where applicable;
- known gaps, baseline failures, and approved exceptions;
- deployment and rollback validation for release-impacting changes.

Never claim a check passed if it did not run to completion on the reviewed commit.

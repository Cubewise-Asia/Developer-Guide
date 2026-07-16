# Secrets and Data Handling

## Classification

Use the approved Cubewise Asia information-classification and handling policy. If a repository has no recorded classification, use the conservative defaults below until the information owner classifies it.

| Default class | Examples | Minimum handling |
|---|---|---|
| Public | Approved public documentation and open-source content | Verify publication approval and remove non-public metadata. |
| Internal | Non-public source code, routine internal architecture, development notes | Approved company systems and identities; no public sharing. |
| Confidential | Customer configurations, contracts, non-public product plans, sanitized-but-linkable operational data | Need-to-know access, approved encrypted storage/transfer, controlled retention. |
| Restricted | Passwords, API keys, tokens, private keys, production/customer data, sensitive personal data, unpatched vulnerability details, incident evidence | Explicit authorization, strongest approved storage and transfer, minimal access and retention, no repository storage. |

Customer, legal, privacy, and contractual classification overrides these defaults. When uncertain, handle the information as Restricted and ask the information owner or ISMS owner.

## What is a secret

Secrets include credentials or material that grants, derives, signs, decrypts, or impersonates access, including:

- passwords, API keys, access and refresh tokens, cookies, session identifiers, and one-time codes;
- private keys, client secrets, signing keys, encryption keys, recovery codes, and certificate bundles containing private material;
- database, SMTP, cloud, SFTP, TM1, OAuth, webhook, and service-account credentials;
- live license material when it contains entitlement or identity secrets;
- complete connection strings, URLs with embedded credentials, and sensitive environment exports.

Placeholders and documented dummy values MUST be obviously non-functional and MUST NOT resemble a real secret format closely enough to trigger accidental use.

## Storage and configuration

- Store secrets only in an approved secret manager, key vault, CI secret store, or protected local mechanism.
- Commit safe <code>.env.example</code> or configuration templates with placeholders, never a populated <code>.env</code>, <code>config.ini</code>, local database, token file, license file, or reference note containing live values.
- Add local secret-bearing paths to <code>.gitignore</code>, but do not rely on ignore rules as the security control.
- Separate secrets by environment and purpose. Development credentials MUST NOT grant production access.
- Limit secret access to the smallest set of people and workloads; review and revoke access when roles change.
- Rotate secrets on the approved schedule and immediately after suspected exposure, unauthorized access, or ownership change.
- Do not hard-code a fallback, default administrator password, shared production secret, or predictable generated token.

Local developer reference files MUST use environment-variable names or placeholders. A file being ignored by Git does not authorize storing shared plaintext credentials in it.

## Use in code and automation

- Read secrets at runtime through the approved provider and keep them out of source, images, packages, caches, and generated frontend bundles.
- Never expose server secrets to browser code.
- Do not pass secrets through command-line arguments when process listings, shell history, CI logs, or audit tools can reveal them.
- Pass only required secret values to a process; do not inherit the entire parent environment.
- Redact authorization headers, cookies, tokens, connection strings, and sensitive payload fields before logging or attaching evidence.
- Do not include secrets in exceptions, metrics labels, traces, screenshots, test snapshots, prompts, comments, commit messages, issues, pull requests, or release notes.
- Compare, store, cache, and delete secrets using approved libraries and lifecycle controls.

## Source and commit checks

Before each commit and pull request:

1. inspect staged and unstaged changes;
2. run the repository's secret scanner and pre-commit hooks;
3. inspect new binaries, archives, images, notebooks, fixtures, databases, and generated files;
4. verify examples contain only non-functional placeholders;
5. verify deleted secrets have been revoked or rotated if they were ever committed or shared.

Secret-scanner baselines MUST contain only reviewed false positives. Never add a real secret to a baseline or broad exclusion. New suppressions require a justification in the pull request.

## Production and customer data

- Use synthetic data for development and automated tests whenever possible.
- Access to production or customer data requires an approved purpose, named owner, least privilege, time limit, and auditable method.
- Copying production data to a developer device, personal cloud, unmanaged tool, public issue, or AI service is prohibited.
- When realistic data is essential, use an approved masked or anonymized dataset and verify that re-identification risk is acceptable.
- Remove direct identifiers and sensitive free text; simple substitution or truncation may not be sufficient anonymization.
- Test datasets MUST follow retention and deletion requirements and MUST NOT be kept indefinitely for convenience.
- Screenshots and screen recordings MUST be reviewed for customer names, usernames, URLs, tokens, browser storage, notifications, and background windows.

## Transfer and sharing

- Use approved encrypted channels and authenticated recipients.
- Verify the recipient, destination, classification, purpose, and minimum necessary content before transfer.
- Do not use public paste sites, personal email, consumer storage, public chat rooms, or URL query strings for non-public data.
- Apply expiration, download restrictions, and access review where the approved platform supports them.
- Record transfers when required by the data owner, contract, privacy process, or incident process.

## Retention and deletion

- Retain information only for the approved business, legal, contractual, support, or security purpose.
- Define retention for logs, test data, exports, backups, artifacts, recordings, and incident evidence.
- Delete data through the approved process, including temporary files, caches, replicas, exported copies, and queued work where applicable.
- Preserve information subject to legal hold or incident evidence requirements; do not delete it through routine cleanup.
- Verify deletion outcomes for sensitive or customer data when the requirement calls for proof.

## Suspected exposure

If a secret or Restricted data may have been exposed:

1. stop further disclosure without destroying evidence;
2. report immediately through the private security/incident channel;
3. revoke or rotate affected credentials and invalidate active sessions as directed;
4. preserve relevant timestamps, commit SHAs, audit logs, destinations, and access evidence;
5. assess repositories, forks, caches, artifacts, CI logs, packages, messages, and downstream systems;
6. remove exposed material using the incident owner's approved method;
7. add detection and regression controls and record corrective actions.

Deleting a file, closing a pull request, or rewriting Git history does not remove copies and is not sufficient containment.

# Branch Management

## Objectives

Branches provide change isolation, independent review, reliable releases, and rollback traceability. Repository maintainers MUST document the approved integration and production branches and enforce them with branch protection or organization rulesets.

## Branch roles

| Branch | Purpose | Required controls |
|---|---|---|
| <code>main</code> or <code>master</code> | Production-ready history | Protected; pull requests only; required checks; independent approval; no force push or deletion. |
| <code>dev</code> | Normal integration base where the repository uses a GitFlow-style model | Protected; pull requests only; required checks; independent approval. |
| Release branch, for example <code>V5.1.0</code> | Stabilization of an approved release | Created from the documented base; accepts only release-scoped fixes; protected while active. |
| Feature or fix branch | Short-lived implementation branch | Created from the approved base; one issue or cohesive change; deleted after merge. |
| Hotfix branch | Urgent production correction | Created from the affected production tag or branch; incident/change approval; merged back to all affected maintained branches. |

Repositories that do not use <code>dev</code> MUST document their alternative flow. Do not create a new permanent branch model as part of an unrelated change.

## Naming

Use lowercase ASCII branch names except where an established release convention uses an uppercase <code>V</code>. Use hyphens in the description.

~~~text
<type>/<issue-id>-<short-description>
~~~

Approved types:

- <code>feat</code> — new user-visible capability;
- <code>fix</code> — defect correction;
- <code>hotfix</code> — approved urgent production fix;
- <code>docs</code> — documentation-only change;
- <code>test</code> — test-only change;
- <code>chore</code> — maintenance with no product behavior change;
- <code>research</code> — time-boxed investigation that is not release code.

Examples:

~~~text
feat/484-rundoc-failure-alerts
fix/870-view-alias-labels
docs/102-secure-release-process
hotfix/615-session-cookie-regression
~~~

If no issue identifier exists, create the issue before the branch. Incident branches MAY use the approved incident identifier.

## Creating and updating a branch

1. Confirm the issue, risk classification, target release, and approved base branch.
2. Fetch the remote and verify the local working tree contains no unrelated changes.
3. Create the branch from the latest approved remote base.
4. Keep the branch current using the repository's documented merge or rebase policy.
5. Never rewrite a shared branch without explicit agreement from all affected contributors.

Force pushing to protected, release, or shared branches is prohibited. If a private feature branch must be rebased, use a lease-protected force push only when repository policy permits it.

## Branch lifespan and scope

- Prefer branches that merge within five working days. Split work that cannot be reviewed safely as one change.
- A branch SHOULD address one issue or one inseparable set of acceptance criteria.
- Do not mix refactors, dependency upgrades, formatting sweeps, and behavior changes unless the issue explicitly requires them.
- Generated files and build artifacts MUST be committed only when repository policy requires them and their provenance is reviewable.
- Delete merged branches unless retention is required for an active release or investigation.

## Release and hotfix propagation

Release fixes MUST be merged back to the integration branch so they are not lost. A hotfix MUST be applied to every supported version affected by the defect using reviewed pull requests or an approved, traceable cherry-pick process.

Do not merge a production branch back blindly when it would include unrelated release-only commits. The release owner MUST choose and document the propagation method.

## Protection baseline

Protected integration, release, and production branches MUST enforce, where supported:

- pull requests before merge;
- at least one independent approval, and two approvals for high-risk changes;
- dismissal or refresh of stale approvals after material changes;
- required CI and security checks;
- resolved review conversations;
- prevention of force pushes and deletion;
- restricted bypass rights with audit logging;
- linear, merge-commit, or squash policy documented per repository;
- signed commits or tags when required by the organizational signing policy.

Temporary bypasses require a recorded reason, named approver, compensating validation, and retrospective review.

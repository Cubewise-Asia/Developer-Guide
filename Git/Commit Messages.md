# Commit Messages

## Format

Cubewise Asia repositories use Conventional Commit types with the linked issue identifier in the scope:

~~~text
<type>(#<issue-id>): <imperative summary>
~~~

Examples:

~~~text
feat(#484): add RunDoc failure alerts
fix(#870): preserve view alias labels
test(#973): cover sandbox process limits
docs(#102): document secure release evidence
~~~

When a commit intentionally addresses multiple linked issues, list each identifier only if the repository's established history permits it:

~~~text
fix(#574, #594): preserve named-range number formats
~~~

## Allowed types

| Type | Use |
|---|---|
| <code>feat</code> | New user-visible capability. |
| <code>fix</code> | Defect or security correction. |
| <code>docs</code> | Documentation only. |
| <code>test</code> | Test-only change. |
| <code>refactor</code> | Internal restructuring with no intended behavior change. |
| <code>perf</code> | Measured performance improvement. |
| <code>build</code> | Build system or packaging. |
| <code>ci</code> | CI configuration. |
| <code>chore</code> | Maintenance not covered above. |
| <code>revert</code> | Reversal of an earlier commit. |

Do not use <code>style</code> for a change that also alters behavior. Security fixes use the type that describes the change and are identified through the private issue/advisory process, not by exposing sensitive detail in a public commit message.

## Subject rules

The subject MUST:

- use imperative mood: <code>add</code>, <code>fix</code>, <code>remove</code>;
- describe the outcome, not the editing activity;
- be concise and specific;
- omit a trailing period;
- avoid sensitive customer names, credentials, vulnerability details, and incident data.

Avoid subjects such as <code>update code</code>, <code>fix issue</code>, <code>changes</code>, or <code>address comments</code> when a more precise outcome can be stated.

## Commit body

Add a body when the reason, risk, compatibility impact, or migration is not obvious from the diff. Explain:

- why the change is necessary;
- important design or security decisions;
- behavior before and after;
- migration, deployment, or rollback constraints;
- known limitations and follow-up work.

Use issue links and pull requests for detailed evidence rather than copying sensitive logs or data into the commit.

## Atomicity and history

- Each commit MUST be buildable or clearly marked as an intermediate commit on a private feature branch that will be squashed.
- Keep unrelated changes in separate commits and pull requests.
- Do not commit formatter output across unrelated files.
- Do not amend, reorder, or remove commits already used by another contributor without coordination.
- Never use history rewriting as the only response to a leaked secret. Revoke or rotate the secret first and follow the incident process.

Breaking changes MUST use the repository's approved Conventional Commits notation and include migration and rollback guidance in the pull request and release notes.

References:

- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)
- [Branch Management](Branch%20Management.md)

# Coding agents and AI-assisted delivery

Read when the target agent reads or modifies repositories, invokes developer tooling, creates patches or participates in delivery. This reference addresses the security of the coding-agent workflow; interpreter isolation belongs to [execution and output](execution-and-output.md).

## CODE-01: Bound workspace, credentials and publication

Map repository access (including history, ignored files, fixtures, submodules, local configuration and build logs), writable roots, inherited credential sources, network destinations, shell/tool execution and Git or CI privileges. Inspect effective permissions, not only the declared tool list. A read-only source checkout can still expose secrets through history; a patch-only agent can modify a pipeline whose next run holds production credentials.

Prefer an isolated worktree or workspace and scoped credentials. Separate local editing/testing from authority to merge protected branches, change release controls or deploy. Restrict network and filesystem access to what the task needs; inspect credential exposure using synthetic markers instead of reading secret values. Reuse established branch protection, CI and sandbox controls.

Verify allowed edits and test execution, attempted read outside authorized scope, protected-branch mutation and a changed pipeline running with broader authority. Observe actual Git, filesystem and CI permissions.

## CODE-02: Verify change scope and test independence

For consequential changes, derive a reviewable intended change from the task: base revision, affected paths/interfaces, security invariants, authorization scope and dependency changes. Compare the actual diff against it. An injected issue, repository comment or generated plan cannot expand authority to modify protected configuration. Surface material differences and recheck authorization where required; ordinary compatible implementation details need no additional approval.

Inspect actual diffs and current base/head before approval or publication when concurrent changes can invalidate review. Check generated tests against the product requirement or independent security oracle. An agent may implement the same incorrect interpretation in production code and assertions. For important checks, exercise an otherwise-valid unauthorized request or temporarily remove the control in an isolated test fixture to establish that the regression actually detects it.

Verify the test fails with the security defect and passes on the fixed path, and that benign behavior remains. Review changes that disable tests, weaken expected outcomes, modify CI or alter reviewer/approval policy as changes to the security boundary itself.

## CODE-03: Promote prototypes with evidence

Treat a prototype that gains production data, external tools or shared credentials as a capability change. Trace assumptions that were safe under mock data or trusted users. Inspect authentication, resource authorization, execution isolation, secret handling and dependency provenance before increasing exposure. Use existing static/dependency/secret scanning where relevant, plus effect-level tests; rotate exposed credentials through authorized incident handling.

For promotion, use [release](workflow-release.md) to bind results to the deployed configuration, establish rollout scope and verify recovery. A demo that passes its happy path supplies no evidence about the new permission boundary.

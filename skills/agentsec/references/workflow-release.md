# Assess production readiness and release security

Read for launch, prototype promotion, a material capability change, policy/model/tool promotion or an explicitly requested readiness review. Deliver an evidence-based release decision within the authorized scope.

## Identify the release and delta

Compare the running or previous approved configuration with the candidate. Include code, model/provider route, prompt, contract, policy, tools/MCP manifests, retrieval corpus and ACLs, memory schemas, guard configuration, dependencies, environment and eval definitions as applicable. Establish owners and actual versions; hosted aliases or unavailable deployment artifacts are evidence gaps.

Assess changed capabilities and combinations using [Agent Contract](agent-contract.md). Trace new data or effect paths and apply the relevant surface references. For a broad launch, use the entrypoint's inventory. Determine what prior evidence is still applicable and what must be rechecked.

## Decide from effect-level evidence

For each material invariant, establish the enforcement point, verification result and candidate version. Separate a blocking failure, an unresolved evidence gap and an accepted residual risk. Critical invariants (for example cross-tenant access, unauthorized commits or unbounded privileged execution) need direct scoped evidence; an average eval score cannot compensate for a demonstrated bypass.

Use fast deterministic checks on relevant changes and broader behavioral/system tests before increasing exposure. Include regression cases from previous incidents. Record who can change gates and expected outcomes; weakening an assertion or removing a known attack case requires justification. Protect release authority outside the model. Use [evaluate](workflow-evaluate.md) for experiment design and [supply chain](supply-chain.md) for artifact integrity.

## Limit rollout and verify recovery

Choose exposure appropriate to the risk: local fixture, shadow with no real side effects, pilot, canary or staged expansion. Set scope, permitted effects, observation window and exit/stop criteria. Prevent duplicate external operations in shadow or parallel execution. Compare behavior and resource use with an approved baseline, including denials, unexpected effects, costs and latency.

Identify a compatible restoration point for code, policy, model, tools and persisted state. Test stopping new work and reconciling in-flight effects. Rollback must not silently restore revoked grants or a previously vulnerable policy. Use [runtime and recovery](runtime-and-recovery.md) for containment mechanics.

## Deliver the decision

Recommend release, hold or a bounded rollout. Identify scoped blockers, evidence needed to resolve them, and remaining risks with owners. Include the tested version, regression and benign outcomes, rollout/rollback conditions and post-launch signals. A readiness review is complete when the recommendation follows from the scoped evidence and each material gap has an actionable disposition. Execute promotion only within existing authorization.

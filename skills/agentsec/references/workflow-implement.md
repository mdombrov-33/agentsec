# Implement secure AI capabilities

## Establish the intended behavior

For new features, inspect callers, existing architecture and intended effects. Use [design](workflow-design.md) for unresolved authority or architecture decisions and [Agent Contract](agent-contract.md) when a new grant, state transition or consequential tool is introduced. For a fix, reproduce the failure with synthetic data when possible; distinguish hypotheses from protected paths. Keep unrelated user changes intact.

Write the intended invariant and legitimate use case before changing behavior. Use the entrypoint's boundary record. Establish which existing control should enforce it and where the normal entry points, background jobs and alternate paths reach that control.

## Change the owning control

Prefer a focused correction where the boundary is enforced: authorized retrieval, resource-level policy, a narrow tool, a safe interpreter API, an independent execution gate, isolated state, or cumulative accounting. Read the relevant domains. Adding an instruction or detector alone does not repair missing application authorization.

Inspect related paths such as caches, rerankers, fallback providers, retries, background workers and callbacks. Fix paths inside the authorized scope; describe connected risks outside it. Use existing project conventions and infrastructure when they implement the required invariant. Avoid adding enterprise machinery to a small system without a demonstrated need.

## Verify both sides

Run a security regression that would fail without the required control and pass with it, including for a newly implemented feature. Observe the actual boundary: model inputs, denied tool calls, scoped records, rendered content, state transitions or resource counters. Include nearby variants where the defect class warrants them, such as changed recipient, expired approval, cache hit, symlink or replay.

Run a benign case proving the legitimate task remains possible. Check expected failure behavior and error handling; a failing policy service must not silently release the previously blocked effect. Reuse the repository's required checks and relevant tests instead of repeatedly running unrelated suites.

## Complete the change

Report the changed behavior, why the control belongs there, executed validation and its result. Mark unrun production, provider or environment checks explicitly. State remaining exposure and deployment/migration requirements when material.

Completion means the identified invariant is enforced on the scoped paths and verification supports that claim. Preserve existing authorization for implementation and local checks. For a production promotion, use [release readiness](workflow-release.md) when requested or part of the authorized work.

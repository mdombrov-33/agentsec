# Agent Contract and policy enforcement

Read when designing or changing delegated authority, reviewing a consequential capability set, or assessing a runtime policy gate. The contract expresses the intended authority. The enforcement points make its security invariants hold.

## CONTRACT-01: Describe the allowed behavior

Inventory actual capabilities, including generic HTTP, shell, database access, background workers and connectors. Record the initiating principal, workload identity, task scope and owner of the agent configuration. Determine which actor can change the contract, grant or tool registry and how changes are audited and revoked.

For a small feature, derive the contract from existing typed interfaces, authorization rules, configuration and tests. For an agent that acts across systems or handles consequential effects, prefer a versioned declarative contract that can be reviewed, checked against the implementation and used by tests. Do not introduce a separate policy platform if existing enforcement provides the same guarantees.

For each capability, specify:

| Field | Decision |
|---|---|
| Operation and effect | Exact action, protected resource, allowed destinations and parameter constraints |
| Principal and grant | Who initiates, resource entitlement, task purpose, delegation lifetime |
| Workflow state | Allowed states, independently verified preconditions, permitted transitions |
| Data and memory | Source scope, processor destinations, permitted writes, reuse and retention |
| Execution | Environment, tool identity/version, approval, idempotency, budget, stop/recovery behavior |
| Verification | Enforcement owner, observable denied effect and ordinary allowed case |

Assess capabilities individually and in combination. An internal read can expose sensitive data; a reversible write can still have a large blast radius. A read tool plus an external message tool can form an unauthorized disclosure path. Reassess when users, data, destinations, tools or autonomy change. Base controls on actual consequences rather than a universal risk-tier label.

Example contract fragment for a synthetic order assistant (application-owned schema):

```yaml
version: 2
capabilities:
  - operation: draft_refund
    resource: order_owned_by_initiating_customer
    states: [eligible]
    max_amount: remaining_refundable_amount
    effect: draft_only
  - operation: submit_refund
    resource: approved_refund_draft
    states: [approved]
    destination: original_payment_method
    approval: exact_operation
    idempotency: required
```

These symbolic values must resolve through trusted application code. The model cannot supply its own eligibility, ownership, approval or effective limit. The manifest is a specification, not a grant by itself. Use the schema and versioning conventions of the target application.

## CONTRACT-02: Compose policy decisions before effects

Resolve authenticated identity, authoritative resource state and operation arguments independently of the model. The applicable contract, entitlement, resource policy, workflow state, environment, approval and budget must all permit an effect. A separate permission rule that allows a tool by name must not bypass another required predicate.

For a multi-step workflow, keep state transitions under trusted code and verify them against the system of record. Check every dispatch path, including callbacks, retries, fallbacks and alternate tools. Avoid caching mutable entitlement, approval or resource state without a justified freshness/invalidation model. Revalidate at the last enforceable boundary. [Identity and tools](identity-and-tools.md) owns argument semantics and approval binding; [runtime and recovery](runtime-and-recovery.md) owns budget reservation and stop propagation.

Use denial by default for unknown capabilities, malformed or unavailable required policy inputs. If an independently safe advisory or draft path is available, use it without releasing the protected operation. Provide a bounded reason and correlation ID for denied requests without disclosing sensitive policy internals. A denial must not trigger ungoverned executor fallback.

For contextual judgment that cannot be captured in deterministic policy, an isolated advisory guard can deny or route the same immutable proposal for review. Its approval cannot override policy or a required human decision. Give it only needed context and no authority to commit; verify error behavior and correlated failure modes using [context and injection](context-and-injection.md).

Verify an otherwise-valid request where exactly one predicate fails, including a stale state, changed recipient, missing approval or expired grant. Repeat through alternate dispatch routes. Test policy unavailability and an ordinary permitted proposal. Observe the resource receipt. Exercise concurrent state/approval changes when the gate depends on mutable state.

## CONTRACT-03: Bind the contract to deployment evidence

Version changes to capability definitions, executable policy, tool identity/schema, tests and deployed configuration. Protect change authority outside the agent. Inspect how policy is generated or loaded, how version compatibility is established, and whether hosts can run an old permissive contract alongside a new restrictive policy. Use integrity/signature verification when artifacts cross a trust boundary.

Test adding a new capability or expanding a grant without the required updated policy and verification. The deployment must reject an incompatible bundle or withhold the new authority. Test a compatible change and rollback, including policy versions and active grants. For rollout/evidence decisions, use [release](workflow-release.md).

# Agent security engineering

The vocabulary used to design, implement, review, verify, and operate secure AI systems with `agentsec`.

## Language

**Agent Contract**:
A declaration of an agent's permitted tools, data access, identities, state transitions, and operational limits. It expresses the intended authority against which implementation and verification are assessed.

**Capability**:
A class of operation an agent can perform, such as reading data, modifying a resource, sending a message, executing code, delegating work, or spending resources.

**Grant**:
The bounded authority of an initiating principal or task to exercise a **Capability**.

**Proposal**:
A model-influenced candidate operation, including its target and arguments, submitted for a decision and possible execution.

**Effect**:
An observable disclosure, resource change, execution, persistent state change, delegation, or consumption of resources.

**Enforcement point**:
The independent control that checks whether a **Proposal** is permitted under the applicable **Grant** before the protected **Effect** occurs.

**Invariant**:
A security condition that must hold across all paths within the agreed scope, including alternatives, retries, and failure handling.

**Workflow**:
A task-specific procedure for accomplishing a security engineering objective, with an observable completion condition.

**Reference**:
Selectively loaded guidance for security decisions at a particular surface or enforcement boundary.

**Security pattern**:
A reusable design that addresses a concrete failure at an enforcement boundary, with conditions for applicability and verification.

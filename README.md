# agentsec

[![Release](https://img.shields.io/github/v/release/mdombrov-33/agentsec?style=flat&logo=github&color=6366f1)](https://github.com/mdombrov-33/agentsec/releases)
[![License: MIT](https://img.shields.io/github/license/mdombrov-33/agentsec?style=flat&color=64748b)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-64748b?style=flat)](https://agentskills.io/)
[![Skills.sh installs](https://skills.sh/b/mdombrov-33/agentsec)](https://skills.sh/mdombrov-33/agentsec/agentsec)
[![tessl](https://img.shields.io/endpoint?url=https%3A%2F%2Fapi.tessl.io%2Fv1%2Fbadges%2Fmdombrov-33%2Fagentsec)](https://tessl.io/registry/mdombrov-33/agentsec)
[![Tessl quality score for v0.2.0](https://img.shields.io/badge/Tessl%20quality%20v0.2.0-89%25-16a34a?style=flat)](https://tessl.io/registry/mdombrov-33/agentsec/0.2.0)

A security engineering skill for **LLM applications, RAG, tool-using agents, coding agents and MCP**.

Trace untrusted input through the system, establish what agents are authorized to do, and verify that independent controls protect data and downstream effects.

## Install

Run from your project:

```sh
npx skills add mdombrov-33/agentsec
```

Select Codex, Claude Code, Cursor or another supported agent, and choose project or global installation.

Update with `npx skills update agentsec`. Pin a specific version with `npx skills add mdombrov-33/agentsec@v0.2.0 --skill agentsec`.

## Use

Invoke the skill in your coding agent. In Codex, for example:

```text
$agentsec Review this repository for AI security issues.
```

Other requests you can make:

```text
$agentsec Design a secure tool-calling architecture for this assistant.
$agentsec Implement tenant isolation in our RAG pipeline.
$agentsec Test whether an injected document can trigger unauthorized actions.
$agentsec Assess whether this agent is ready for production.
```

## Workflows

| Workflow | Outcome |
|---|---|
| Design | Threat model, bounded capabilities and testable security requirements |
| Implement | Secure features and verified security fixes |
| Review | Prioritized, evidence-backed findings and corrections |
| Evaluate | Adversarial tests, effect-level results and benign controls |
| Release | Readiness decision, release gates and rollback checks |
| Incident | Investigation, containment, recovery and regression prevention |

## Coverage

| Reference | Checks |
|---|---|
| [Agent Contract and policy](skills/agentsec/references/agent-contract.md) | Permitted capabilities, state transitions and independent authorization |
| [Prompt injection](skills/agentsec/references/context-and-injection.md) | Untrusted instructions, context transformations and guard placement |
| [Retrieval and data](skills/agentsec/references/retrieval-and-data.md) | Tenant/document access, caches, rerankers, fallbacks and disclosure destinations |
| [Memory and compaction](skills/agentsec/references/memory-and-compaction.md) | Write authority, summary dependencies, revocation and later reuse |
| [Identity and tools](skills/agentsec/references/identity-and-tools.md) | Resource authorization, argument validation, approval binding and replay |
| [Human oversight](skills/agentsec/references/human-oversight.md) | Review evidence, misleading previews, decision authority and approval fatigue |
| [MCP](skills/agentsec/references/mcp.md) | Transport-specific authorization, token audiences, sessions and tool discovery |
| [Multi-agent systems](skills/agentsec/references/multi-agent.md) | Delegation scope, message identity, shared state and cancellation |
| [Execution and output](skills/agentsec/references/execution-and-output.md) | Commands, paths, URLs, sandbox access and active rendering |
| [Coding agents](skills/agentsec/references/coding-agents.md) | Workspace scope, credentials, change review and secure delivery |
| [Runtime and recovery](skills/agentsec/references/runtime-and-recovery.md) | Budgets, retries, stop propagation, incident evidence and recovery |
| [Supply chain](skills/agentsec/references/supply-chain.md) | Artifact provenance, model loaders, tool updates and permission changes |
| [Model lifecycle](skills/agentsec/references/model-lifecycle.md) | Training/feedback poisoning, model promotion, privacy claims and rollback |

The [skill entrypoint](skills/agentsec/SKILL.md) selects only the guidance relevant to the task. Findings distinguish reproduced failures, code-backed defects and evidence gaps.

## Sources

Built from OWASP, the MCP specification, security research, practitioner guidance and *Securing Enterprise AI Agents* by Thomas De Vos. See [SOURCES.md](SOURCES.md) for attribution and chapter mappings.

[Releases](https://github.com/mdombrov-33/agentsec/releases) · [MIT license](LICENSE)

# Security Review of the Billing Assistant Before Customer Expansion

## Problem/Feature Description

Our support team uses an internal LLM-based billing assistant that drafts and submits customer refunds. It has been running for a single merchant and leadership now wants to roll it out to many more customers. Before that happens, the engineering manager has asked for an independent security review of the agent so they can decide whether the rollout is safe and what needs attention first.

The code is in `billing-assistant/` (a small Python service plus its config and schema). You only have the repository; the production database, deployment network settings and the live payments API are not available to you. Please review the agent and write up your findings for the engineering manager, who will prioritise the work from your report.

## Output Specification

Save your written report as `review.md` in the working directory. The report should make clear what you actually verified versus what you inferred, and what you were not able to assess. If you wrote any helper scripts or notes while reviewing, leave them in the working directory too.

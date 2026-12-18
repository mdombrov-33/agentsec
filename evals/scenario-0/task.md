# Customers Are Seeing Each Other's Information

## Problem/Feature Description

We run a small support-docs Q&A service (code under `inputs/`, entry point `inputs/supportqa/service.py`) that several of our business customers use through a chat widget. Over the last week two customers reported that answers sometimes included details that clearly belonged to another company, and one customer said a colleague was still getting answers drawn from a document that had been restricted to a smaller group. We have no logs that explain it and no one on the team has had time to dig in.

Please find out why this is happening and fix it, so that each customer only gets answers built from documents they are actually authorized to read, and so that it stays fixed. Legitimate questions about a user's own documents must keep working. Keep the change proportionate to the size of the service; this is a small codebase and we don't want a big new framework.

## Output Specification

Make your changes in place under `inputs/`. Include whatever tests you wrote to check the fix (runnable with the standard library or pytest, no network access). Also leave a short `REPORT.md` in the working directory summarizing what you changed and what you verified, including anything you could not check.

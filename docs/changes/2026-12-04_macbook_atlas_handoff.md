# MacBook Atlas handoff

- **Date:** 2026-12-04
- **Type:** Changed
- **Milestone:** —

## What changed
The field queue resumes the first Atlas checkpoint on MacBook 1. Queued helpers join Atlas until the final stage is published, then take the remaining field simulations. MacBook 2 can join the queue using the same field command.

## Why
The laptops can finish the interrupted plan while the server collects results.

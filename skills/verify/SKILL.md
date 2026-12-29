---
name: verify
description: Establish or exercise repeatable checks for substantial builds and cross-system behavior.
---

# Verify behavior

Start from the user's acceptance criteria, a documented contract or an independently derived example. Identify the observation that would disprove success. For fixes, show the reproducer fails before the correction when practical.

Find the project's verification entry points in relevant instructions, scripts, test fixtures, CI or run documentation. Inspect side effects before running them. When building a substantial project without a usable check, establish one early in the project. Prefer a small executable test or smoke command with disposable data, clear failure signals and brief local setup instructions. Run it from a clean starting state.

## Test the actual claim

Run relevant repository checks and inspect what ran, including skips. Choose the lowest-cost additional probe that reaches any untested boundary.

- For a service, start the current build locally, wait for readiness and send real requests. Check returned values and durable side effects independently. Restart or replay when persistence or retry behavior matters.
- For a UI, drive the user journey in a browser. Inspect rendered state at the relevant sizes and capture screenshots when appearance matters.
- For a CLI or container, exercise the intended entry point. Inspect outputs, exit status and resulting state. A successful build or healthy process alone cannot establish the user outcome.

Try a plausible failure or boundary case. Check for partial writes or unintended effects. Use isolated resources and clean up only what you started or created. Never point a probe at production without authorization.

## Close the gap

For subjective quality or architectural risks, use judgment or a focused independent review alongside observable evidence. A verdict cannot replace a check.

Under implementation authority, isolate failures, correct the cause and repeat affected checks, including the user journey. For verification alone, use disposable probes and report reproducible findings without editing project files. If a check is blocked, try a safe alternative and state what it leaves unproven.

Report what you exercised, expected versus observed behavior and any remaining gaps. Keep unmet or unverified criteria open.

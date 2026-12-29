---
name: verify
description: Establish repeatable checks or verify real behavior across application boundaries.
---

# Verify behavior

Start from the requested outcome, acceptance examples and affected contracts. Identify what would disprove success and what existing consumers must still observe.

Find relevant instructions, scripts, fixtures, CI and run commands. Inspect side effects. Use disposable resources and clean up only what you created. Never probe production without authorization. For verification alone, leave project files untouched and report reproducible findings.

For substantial builds, establish a repeatable path from declared dependencies and local configuration to a running application and a check with a clear failure signal. Document portable project commands and sample data. Try them in a clean environment when feasible.

## Observe the outcome

Run focused checks as you iterate. For fixes, demonstrate the failure before changing code when practical. For uncovered behavior, choose the cheapest probe that reaches the relevant boundary. Confirm you're exercising the changed code.

- For services, start the current build locally, wait for readiness and send real requests. Check responses and side effects. Restart or replay where durability matters.
- For a UI, drive the journey in a browser. Inspect rendered state at relevant sizes and capture screenshots when appearance matters.
- For a CLI or container, invoke the intended entry point. Inspect outputs, exit status and resulting state.

Try a realistic failure case. Check for partial writes. For changed interfaces, exercise an existing caller or saved fixture alongside the new path.

## Close the gap

With implementation authorized, correct the cause and repeat affected checks, including the journey. If recurrence warrants a safeguard, target the underlying rule with the simplest project-local check. Where practical, show it catches the defect and still permits valid behavior.

Before delivery, run the broader project checks warranted by the change. Inspect failures and skips. Use judgment or independent review for subjective risks. A verdict cannot replace a check.

If blocked, try a safe alternative. At handoff or checkpoint, tie material claims to expected versus observed results and keep unmet or unverified criteria open.

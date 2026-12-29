---
name: verify
description: Establish repeatable checks or verify real behavior across application boundaries.
---

# Verify behavior

Start from the requested outcome, acceptance examples and affected contracts. Identify what would disprove success and what existing consumers must still observe. For fixes, demonstrate the failure before the correction when practical.

Find relevant instructions, scripts, fixtures, CI and run commands. Inspect side effects. Use disposable resources and clean up only what you created. Never probe production without authorization. For verification alone, leave project files untouched and report reproducible findings.

For substantial builds, close setup gaps early. Provide the smallest repeatable path from declared dependencies and local configuration to a running application and a check with a clear failure signal. Document portable project commands and sample data. Try them in a clean environment when feasible.

## Observe the outcome

Map each material claim to evidence. Inspect what repository checks actually ran, including skips. For uncovered behavior, choose the cheapest probe that reaches the relevant boundary. Confirm you're exercising the changed code.

- For services, start the current build locally, wait for readiness and send real requests. Check both responses and side effects. Restart or replay where durability matters.
- For a UI, drive the journey in a browser. Inspect rendered state at relevant sizes and capture screenshots when appearance matters.
- For a CLI or container, invoke the intended entry point. Inspect outputs, exit status and resulting state.

Try a realistic failure or edge case. Check for partial writes. For changed interfaces, exercise an existing caller or saved fixture alongside the new path. Use judgment or independent review for subjective risks. A verdict cannot replace a check.

## Close the gap

With implementation authorized, isolate failures, correct the cause and rerun affected checks, including the journey. If blocked, try a safe alternative and identify what remains unproven. At delivery or a requested checkpoint, report the checks and expected versus observed behavior for that increment. Keep unverified or unmet criteria open.

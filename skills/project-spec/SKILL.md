---
name: project-spec
description: Discover requirements, shape or resume a substantial software project or feature.
---

# Project spec

Keep planning-only proposals in chat unless asked to save them. For authorized substantial builds or a requested milestone pause, record agreed behavior for the whole build before coding, including later increments. Reuse the project spec or start a short `SPEC.md`. A clear small edit needs only the request.

## Work backward from use

Start with the person, their goal and the smallest useful journey from trigger to observable outcome. In an existing system, identify what changes, what must still work and any gap between the contract and actual behavior. For a new or changed interface, try a realistic example of how a caller handles success and failure before choosing internals.

Explore consequential branches such as interruption, invalid input, permissions or retries. In collaborative discovery, invite the user's choice on a concrete scenario. If row 80 fails, should the first 79 stay saved? Explain the stakes, recommend a direction and reflect the answer in an acceptance example. In autonomous work, infer low-risk details and ask only about consequential gaps evidence can't settle.

## Make it transferable

Write for an engineer without the conversation. Capture the objective, journeys, scope and exclusions. Separate confirmed constraints from assumptions and proposed designs. For each important outcome, give the starting state, action, expected result and how to observe it. Include failure effects and compatibility promises. See the [worked example](references/example.md) if useful.

Resolve contradictions. Could every check pass while a user or existing consumer still fails? Close that gap. Never weaken acceptance to fit the code.

## Choose an approach

For consequential choices, compare viable designs against existing boundaries, ownership and invariants. What observation would change the decision? Where useful, get that evidence with a small disposable probe or benchmark. Keep experiments separate from production changes. For planning or review alone, leave project files untouched. Use a sketch or an in-memory probe where appropriate and label untested assumptions.

When sequencing matters, outline working increments in dependency order with a check for each. Address decisive uncertainties early. Continue through authorized implementation, adapting the design as evidence changes.

## Resume

When pausing a build, keep one checkpoint in the spec or existing tracker with current state, a portable check command, open risks and the next unchecked outcome. Omit machine paths and session restrictions. On return, compare the checkpoint to actual changes and rerun the check. Retire it when done.

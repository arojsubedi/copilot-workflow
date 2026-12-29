---
name: project-spec
description: Discover requirements, shape or resume a substantial software project or feature.
---

# Project spec

For substantial builds or a requested milestone pause, save the agreed behavior for the whole build before coding, including later increments. Reuse the project spec or start a short `SPEC.md`. For a single small edit, use the request directly. Keep planning-only proposals in chat unless asked to save them.

## Discover the behavior

Start with the person, their goal and a concrete journey from trigger to observable outcome. For a new project, find the smallest useful experience. For an existing feature, distinguish documented promises from observed behavior. Check representative callers, stored data, tests or a running example. Identify what changes, what must keep working and any gaps.

Explore consequential branches such as interruption, invalid input, permissions or retries. Resolve technical questions from evidence. For product choices, show how plausible answers change the journey, explain why it matters and recommend a direction. If row 80 fails, should the first 79 stay saved?

In collaborative discovery, invite the user's choice on the most important scenario, then reflect the answer in an acceptance example and follow its implications. Leave room to revise before building. In autonomous work, infer low-risk details and ask only about unresolved consequential choices. Leave dependent work open until answered.

## Make it transferable

Write for an engineer without the conversation. Capture the objective, journeys, scope and exclusions. Separate confirmed constraints from assumptions and proposed design. For each important outcome, give the starting state, action, expected result and how to observe it. Include failure effects and compatibility promises. See the [worked example](references/example.md) if useful.

Walk the examples against the requirements. Resolve contradictions. Could every check pass while a user or existing consumer still fails? Close that gap. Flag speculative targets as proposals.

## Build and resume

Where useful, sketch the approach at existing architectural boundaries and sequence working increments with a check for each. Test the riskiest assumption early. Continue through authorized implementation, respecting requested stops. Adapt the design to evidence. Never weaken acceptance to fit the code.

When pausing a build, leave one brief checkpoint in the spec or existing tracker with current state, a portable check command, open risks and the next unchecked outcome. Keep session restrictions and machine paths out of the spec. On return, inspect the actual diff and rerun the relevant check before relying on it. Retire the checkpoint when done.

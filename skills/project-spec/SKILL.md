---
name: project-spec
description: Discover requirements and shape or resume a substantial software project or feature.
---

# Project spec

Use a durable spec when several decisions, interfaces or sessions must agree on behavior. Reuse a relevant project document or start one short `SPEC.md` near the work. Keep a proposal in chat unless a file is requested. For a narrow change with clear expectations, use those directly.

## Discover the problem

Identify who needs the change, what they do today and what success looks like. Inspect existing examples, contracts, affected consumers and constraints before asking. In a new project, start from the user's desired experience. Distinguish stated requirements from current behavior, assumptions and proposed design choices.

Walk through a representative journey from trigger to observable result. Look for the decision most likely to change it. What happens on interruption, invalid input or retry? Who can see or change the result? Pursue only relevant branches.

Interview the user about consequential gaps that evidence cannot settle. Offer a concrete scenario with plausible outcomes, explain the trade-off and recommend a default. For instance, if row 80 is invalid, should the first 79 remain saved? Follow up where an answer changes the design. Leave unresolved choices open and pause only the work they govern.

## Make it testable

Write for someone without the conversation. Cover the objective, journeys, scope and exclusions, confirmed constraints, important assumptions and decisions. Give observable acceptance examples with starting state, action and expected result, including what must remain unchanged on failure. See the [worked example](references/example.md) if useful.

Before building, walk the examples against the requirements. Resolve contradictions and missing outcomes. Could an implementation pass all the checks yet fail the main journey? Strengthen weak criteria. Label suggested targets as proposals until supported. Keep speculative improvements out of scope.

## Deliver and resume

Where dependencies or uncertainty matter, outline a technical approach and sequence of working increments, each with a check. Test the riskiest assumption early. With implementation authorized, proceed without a separate sign-off. Revise the approach as evidence changes. Keep the spec and tests aligned with intent without relaxing a criterion to fit the code.

Across sessions, maintain one short checkpoint near the spec with the current state, reproduction command, open risks and next unchecked outcome. On return, compare it with the actual changes and rerun the relevant check. Retire the checkpoint when done.

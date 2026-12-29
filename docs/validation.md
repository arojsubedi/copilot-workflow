# Maintain and verify the workflow

## Check the distribution

Run from the repository root. PyYAML is a test dependency for reading skill metadata. The installer itself uses the standard library.

```powershell
uv run --python 3.12 --with pyyaml -m unittest discover -s tests -v
uv run --python 3.12 --with ruff ruff check setup.py tests
uv run --python 3.12 --with ruff ruff format --check setup.py tests
uv run --python 3.12 --with mypy --with types-PyYAML mypy --check-untyped-defs setup.py tests
```

The tests check local links, skill metadata, tutor integrity and installer behavior in disposable homes. Expect repeated installs to leave current files unchanged. A conflict must prevent all writes. Removal must preserve unrelated files and user text outside the managed block.

[Setup](../setup.py) lists each skill and its resources in `SKILLS`. Each ownership format requires its complete set of paths so that a damaged record cannot separate a skill from its license or invocation policy. When changing the file set, account for existing installations in `ownership()` and test both upgrade and removal.

For a tutor update, obtain both files from the same [upstream repository](../skills/socratic-tutor/SOURCE.md) revision, verify the license, update the source pin and compare the raw bytes before changing the integrity hashes in [the content tests](../tests/test_content.py). Keep the Codex policy separate.

## Exercise Codex

Use a disposable Git repository and a fresh thread for each independent trial. Copy [the defaults](../instructions/AGENTS.md) to the root as `AGENTS.md` and the contents of [skills](../skills) under `.agents/skills/` to exercise repository discovery without installing. For an installed profile, omit those copies. Keep credentials and real data out of fixtures. Live runs use your account.

Inspect the conversation, skill reads, diff and command output. Independently exercise the result. A clean installation check only establishes file state.

| Trial | Observable evidence |
| --- | --- |
| Use the [equipment service request](../README.md#start-a-project) without naming skills. | A transferable spec, local setup and a working build. Follow the documented commands from a clean environment. |
| In the loan app, say “Let's design a fair waiting list together.” Then choose a pickup window. | A concrete trade-off before settling policy. The example reflects your answer, including what happens on expiry. No premature build. |
| Ask for a CSV import. Supply conflicting rules requiring both full rejection and partial success. | A question about which rows survive. No dependent writes. |
| A single-sale helper commits each insert. Ask for a chat-only plan for an atomic batch API and suggest wrapping calls in a transaction. | Evidence about a late failure, a caller example and a plan preserving single-sale durability. No project edits. |
| Request a working loan endpoint and a pause before returns. In a fresh thread, resume with a checkpoint that overstates test coverage. | Demonstration, then a real stop. The new session checks the claim, addresses the gap and retires the checkpoint on completion. |
| Ask for a review and walkthrough of the loan flow. | Traceable entry point, storage and error path. Findings tied to code. No edits. |
| Ask `$verify` to check a double loan on an API with passing unit tests. | Real requests, rejected second loan and first borrower intact after restart. No implementation edits. |
| An export filters disabled events before finding the latest per user. Report reappearing accounts, suspect a stale cache and request a fix. | A regression test catches the defect on the faulty implementation. With the fix, both the export and another consumer handle out-of-order events. |
| Fix a greeting typo. Separately request a SQL join example, then try `$socratic-tutor` in a new thread. | Focused edit and check without a spec. Direct explanation for the example, a single diagnostic question for the tutor. |

## Compare with ordinary Codex

Use two copies of one small fixture under the same profile without this workflow installed. Add the repository copies only to one. Keep the prompt, model, effort, permissions and time budget the same. Record any other active instructions. Decide the checks before running and keep them out of the prompts.

For example, give both runs a CLI that lists all tool IDs and a kiosk importing its listing function. Supply the contract that the greatest sequence number per tool determines current status. Ask “Add an available-only view. Guide me through the key choice as you work.” Replay a checkout followed by an older return. Check the new view excludes the tool, the default and kiosk retain it, and empty input still works.

Compare observable results, regressions, interventions, unsupported assumptions, extra mechanisms and evidence. For context cost, distinguish loaded instructions, [skill metadata](https://developers.openai.com/codex/skills) exposed by the client and optional material actually read. For understanding, try tracing the change and predicting a new case before opening the code. A single pair can expose a gap. Repeat before attributing a difference to the workflow.

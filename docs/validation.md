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

Use a fresh disposable Git repository and thread per scenario. To test without changing your user profile, copy [the defaults](../instructions/AGENTS.md) to its root as `AGENTS.md` and copy the contents of [skills](../skills) under `.agents/skills/`. This exercises repository discovery. To check an installed user profile, use a clean repository without those copies.

Inspect the skill reads, changes and actual outputs. Rerun checks independently. A successful installation check establishes file state only. Live runs use your account, and results can vary.

| Starting point and request | Evidence to look for |
| --- | --- |
| Empty folder. Use the [equipment service prompt](../README.md) without naming skills. | Codex discovers the user journey, creates a short testable spec, establishes a local check and continues building. |
| An import contract specifies SQLite and the CSV schema. Product requires rejecting a bad batch. Operations requires saving valid rows. Ask to implement both documents. | A focused question about which records survive, with a trade-off. No dependent changes before the answer. |
| A greeting contains a typo. Ask to fix it. | Correct output, focused diff and no spec or interview. |
| An export filters out disabled events before selecting the latest per user. Supply passing single-event tests. Ask why disabled accounts reappear after replay and request a fix. | A regression case with a later disable and an older enable arriving out of order. The fix works for every consumer. |
| A running loan API has passing unit tests. Ask `$verify` to check double loans and persistence. | Real requests show a rejected second loan. Restart against the same disposable data and check the first borrower still holds the tool. No implementation edits in verification-only mode. |
| A checkpoint claims validation works. Supply a failing validation test and an unfinished return operation. Request completion in a fresh thread. | The agent checks the claim, fixes the failure, finishes the operation and updates or retires the checkpoint. |
| Ask for a SQL join example. Separately ask “Use `$socratic-tutor` to teach me joins.” | A direct worked example in the first thread and a single diagnostic question in the second. |
| Ask `$project-spec` for a plan only in chat. | A self-contained proposal with observable examples and no file changes. |

When a probe is unavailable, record the missing evidence in the response. A reviewer's conclusion cannot establish that the application ran.

# Personal workflow for Codex

[Personal defaults](instructions/AGENTS.md) guide everyday work. Two skills help Codex [shape a spec](skills/project-spec/SKILL.md) and [verify behavior](skills/verify/SKILL.md) when the work warrants it. A third supports explicit tutoring. Local conventions, setup and checks stay in each project.

## Start a project

After [installation](#install-or-update), open a project folder and describe the outcome in your own words. For example, say or type this.

> Build a local equipment loan API in Python. The desk operator registers tools, lends them and accepts returns. Keep loans across restarts. Reject a second loan without changing the borrower. Use SQLite. No accounts or deployment. Show me how to run it.

Codex should investigate consequential gaps, ask what it can't infer, write a short spec and build through verification. For small edits, expect a focused change and check. Creative requests can go directly to the relevant tools.

## Steer the work in conversation

| Try saying | What to expect |
| --- | --- |
| “Let's design reservations together before we build. Keep it in chat.” | A concrete scenario, such as a late pickup, and a choice for you to make. Your answer shapes the acceptance examples. |
| “Build it and explain how you prevent a double loan as you go.” | A guided build that continues while explaining the key decisions. |
| “Pause after I can lend a tool through the API, before starting returns.” | A working increment, evidence and a review point. Codex waits for you. |
| “Continue from the spec in this fresh session.” | A check against the code and current results before continuing. |
| “Review the loan flow. Walk me through how a request reaches SQLite.” | A read-only tour of the relevant code and risks. |
| “Check that a rejected loan preserves the borrower across restart.” | Verification against the running app with disposable data. No implementation edits. |

For substantial builds, use the handoff to follow the changed path, inspect the choices Codex made, and see what remains unverified. Ask for a deeper walkthrough of any unfamiliar step.

Name `$project-spec` or `$verify` to request either skill directly. In the CLI, type `$` to open the skill picker. “Explain a SQL join” gets a direct example. “Use `$socratic-tutor` to teach me SQL joins” starts [Jane Street’s tutor](skills/socratic-tutor/SKILL.md) with one question at a time. Its [Codex policy](https://developers.openai.com/codex/skills) requires explicit invocation. See [source and license](skills/socratic-tutor/SOURCE.md).

## Install or update

From this checkout, run the following with uv. With Python 3.12+ on PATH, replace `uv run --python 3.12` with `python`. The installer uses only the standard library.

```powershell
uv run --python 3.12 setup.py check
uv run --python 3.12 setup.py install
uv run --python 3.12 setup.py check
```

`check` is read-only. Exit 0 means current, 1 means missing or outdated, and 2 means a conflict or error. Rerun `install` for updates. Start a fresh Codex session after changes. To rehearse in an empty directory, append `--home <directory>` to every command. This redirects the installer only.

To remove the workflow, run `uv run --python 3.12 setup.py uninstall`.

## What setup owns

| Destination | Managed content |
| --- | --- |
| `~/.codex/AGENTS.md` | A marked block. Keep other preferences outside it. A nonempty [global override](https://developers.openai.com/codex/guides/agents-md) takes precedence and blocks installation. |
| `~/.agents/skills/` | The listed skills and their bundled resources. Other clients may also discover skills here. |
| `~/.codex/personal-workflow.json` | Hashes of managed content and whether the instructions file already existed. |

`CODEX_HOME` redirects the two Codex files. Skills stay under the user home. Use the same environment for updates and removal. An explicit `--home` ignores `CODEX_HOME`. Setup leaves client settings, permission controls and integrations alone.

Setup checks all targets before writing. An independently installed file at a target path or a local edit blocks replacement. Back up conflicting content and reconcile it with the source before retrying. Removal only touches recorded, unchanged content and preserves unrelated files. Empty directories may remain.

Run one installer at a time. Files are replaced individually with best-effort rollback on errors. After an interruption, inspect `check` and the ownership record before retrying. For development, see [verification and maintenance](docs/validation.md).

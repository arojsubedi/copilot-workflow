# Personal workflow for Codex

Give Codex a goal and the constraints that matter. For small changes it works directly. For a substantial build it discovers requirements, writes a short spec and delivers working increments. Ask for a plan only to explore the design without changing the project.

## Start a project

Open a project folder in Codex and try this request.

> Build a local equipment loan API in Python. The desk operator needs to register tools, lend them and accept returns. Keep loans across restarts. A second loan must leave the first borrower intact. Use SQLite. No accounts or deployment. Show me how to run it.

Codex should investigate before asking about decisions that change the outcome. A saved spec captures the intended behavior and how to recognize success. Local commands, fixtures and checks belong in the project. For longer work, resume with “Continue from the spec and check the current state before trusting the checkpoint.”

## Choose the level of help

[Personal defaults](instructions/AGENTS.md) apply across projects. Project instructions supply local constraints. Skills add detail on demand.

| Request | What to expect |
| --- | --- |
| “Fix the typo in this command's help.” | A focused change and a proportionate check. |
| “Use `$project-spec` to shape this feature. Plan only, in chat.” | [Requirements discovery](skills/project-spec/SKILL.md), trade-offs and testable examples. |
| “Use `$verify` to check that a rejected loan preserves the borrower.” | [Behavioral checks](skills/verify/SKILL.md) and evidence. A verification-only request leaves the implementation alone. |
| “Explain a SQL join with an example.” | A direct explanation. |
| “Use `$socratic-tutor` to teach me SQL joins.” | [Jane Street's tutor](skills/socratic-tutor/SKILL.md) starts a diagnostic, one question at a time. [Source and license](skills/socratic-tutor/SOURCE.md). |

The spec and verification skills can be selected automatically. Name them explicitly when you want a particular workflow. The tutor uses Codex's [explicit invocation setting](https://developers.openai.com/codex/skills). In the CLI, type `$` to open the skill picker. A separate review can help with a consequential design choice. Ask a native subagent to challenge a specific risk without editing, and have the primary agent exercise the behavior.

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

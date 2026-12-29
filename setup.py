"""Manage personal Codex instructions and skills with Python 3.12+."""

import argparse
import codecs
import hashlib
import io
import json
import os
import re
import stat
import sys
import tempfile
from contextlib import ExitStack
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
# Only shipped paths can be installed or removed, even if a record is corrupt.
SKILLS = {
    "project-spec": ("references/example.md",),
    "verify": (),
    "socratic-tutor": ("LICENSE.md", "SOURCE.md", "agents/openai.yaml"),
}
FILES = tuple(
    f"{name}/{file}"
    for name, resources in SKILLS.items()
    for file in ("SKILL.md", *resources)
)
BEGIN = b"<!-- personal-codex-workflow begin -->"
END = b"<!-- personal-codex-workflow end -->"
TRAILER = END + b"\n\n"


def read_file(path: Path) -> bytes | None:
    """Reject redirected paths and special files before reading or replacing them."""
    for part in (*reversed(path.parents), path):
        try:
            info = part.lstat()
        except FileNotFoundError:
            return None
        if stat.S_ISLNK(info.st_mode) or part.is_junction():
            raise ValueError(f"Refusing linked path {part}")
        if part == path:
            if not stat.S_ISREG(info.st_mode):
                raise ValueError(f"Expected a regular file at {part}")
        elif not stat.S_ISDIR(info.st_mode):
            raise ValueError(f"Expected a directory at {part}")
    return path.read_bytes()


def source_bytes(relative: Path) -> bytes:
    data = read_file(SOURCE / relative)
    if not data or not data.strip():
        raise ValueError(f"Missing or empty source {relative}")
    return data


def instruction_block() -> bytes:
    data = source_bytes(Path("instructions/AGENTS.md"))
    body = data.decode("utf-8-sig").replace("\r\n", "\n").rstrip().encode()
    if not body or BEGIN in body or END in body:
        raise ValueError("Empty instructions or reserved installer marker")
    return BEGIN + b"\n" + body + b"\n" + TRAILER


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def ownership(data: bytes | None, path: Path) -> dict:
    if data is None:
        return {}
    try:
        state = json.loads(data)
    except ValueError as error:
        raise ValueError(f"Unreadable ownership record at {path}") from error
    expected_files = set(FILES)
    single_fields = {"instructions", "skill", "had_file"}
    if isinstance(state, dict) and state.keys() == single_fields:
        # Convert the single-skill record in memory. Only install writes the new record.
        single = "project-spec/SKILL.md"
        expected_files = {single}
        state["files"] = {single: state.pop("skill")}
        state["version"] = 2
    if not (
        isinstance(state, dict)
        and state.keys() == {"version", "instructions", "files", "had_file"}
        and state["version"] == 2
        and isinstance(state["had_file"], bool)
        and isinstance(state["files"], dict)
        and state["files"].keys() == expected_files
        and all(
            isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)
            for value in (state["instructions"], *state["files"].values())
        )
    ):
        raise ValueError(f"Invalid ownership record at {path}")
    return state


def split_instructions(
    data: bytes | None, state: dict, path: Path
) -> tuple[bytes, bytes]:
    """Keep all surrounding bytes, including a pre-existing UTF-8 BOM."""
    if data is None:
        return b"", b""
    data.decode("utf-8-sig")
    if not state:
        if BEGIN in data or END in data:
            raise ValueError(f"Unowned workflow markers in {path}")
        prefix = codecs.BOM_UTF8 if data.startswith(codecs.BOM_UTF8) else b""
        return prefix, data.removeprefix(prefix)
    before, start, rest = data.partition(BEGIN)
    body, end, after = rest.partition(TRAILER)
    if (
        not end
        or data.count(BEGIN) != 1
        or data.count(END) != 1
        or digest(start + body + end) != state["instructions"]
    ):
        raise ValueError(f"Missing or edited managed section in {path}")
    return before, after


def replace_file(path: Path, data: bytes | None) -> None:
    if data is None:
        path.unlink()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
            temp = Path(handle.name)
            handle.write(data)
        if path.exists():
            temp.chmod(stat.S_IMODE(path.stat().st_mode))
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def manage(action: str, home: Path, codex: Path) -> int:
    instructions = codex / "AGENTS.md"
    skills = home / ".agents" / "skills"
    record = codex / "personal-workflow.json"
    prior = read_file(record)
    state = ownership(prior, record)
    if action == "uninstall" and not state:
        print(f"No ownership record at {record}. Nothing removed.")
        return 0

    current = read_file(instructions)
    before, after = split_instructions(current, state, instructions)
    original = {instructions: current}
    desired: dict[Path, bytes | None] = {}
    owned = state.get("files", {})
    removing = action == "uninstall"
    hashes = {}
    for relative in owned if removing else FILES:
        path = skills / relative
        installed = read_file(path)
        if installed is not None and digest(installed) != owned.get(relative):
            raise ValueError(f"Unowned or locally edited skill file at {path}")
        original[path] = installed
        if removing:
            desired[path] = None
        else:
            payload = source_bytes(Path("skills") / relative)
            desired[path] = payload
            hashes[relative] = digest(payload)

    if removing:
        remaining = before + after
        new_file = (
            remaining
            if remaining or (state["had_file"] and current is not None)
            else None
        )
        new_record = None
    else:
        override = codex / "AGENTS.override.md"
        if (read_file(override) or b"").strip():
            raise ValueError(f"{override} shadows global AGENTS.md")
        block = instruction_block()
        new_file = before + block + after
        new_state = {
            "version": 2,
            "instructions": digest(block),
            "files": hashes,
            "had_file": state.get("had_file", current is not None),
        }
        new_record = (json.dumps(new_state, indent=2, sort_keys=True) + "\n").encode()

    original[record] = prior
    desired[instructions] = new_file
    desired[record] = new_record
    changes = [path for path in original if original[path] != desired[path]]
    if not changes:
        print(f"Current at {instructions} and {skills}")
        return 0
    if action == "check":
        for path in changes:
            print(f"Missing or out of date: {path}")
        return 1

    # Preflight is complete. Replace the record last and undo earlier writes on I/O errors.
    with ExitStack() as rollback:
        for path in changes:
            replace_file(path, desired[path])
            rollback.callback(replace_file, path, original[path])
        rollback.pop_all()
    for path in changes:
        print("Removed" if desired[path] is None else "Updated", path)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "check", "uninstall"])
    parser.add_argument(
        "--home", type=Path, help="Isolated home for both paths, ignoring CODEX_HOME"
    )
    args = parser.parse_args()
    try:
        home = (args.home or Path.home()).expanduser().resolve()
        codex = home / ".codex"
        if args.home is None and os.environ.get("CODEX_HOME"):
            codex = Path(os.environ["CODEX_HOME"]).expanduser().absolute()
        return manage(args.action, home, codex)
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Workflow error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(errors="backslashreplace")
    sys.exit(main())

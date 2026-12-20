"""Build dist/directory/magos/, the instructions-only plugin folder for the plugin directory.

Run from anywhere: python directory/build_directory_package.py
The folder is generated and not tracked: a git clone of the repository must not carry a second copy of every skill
and a second plugin manifest (tests/codex/contracts, install-layout). dist/ is git-ignored.
Every edit is anchored on text, not on line numbers, and fails loudly when its anchor is missing or ambiguous.
The folder is built beside the old one and swapped in only after it passes its own checks.
"""
import json
import pathlib
import re
import shutil
import sys

SRC = pathlib.Path(__file__).resolve().parent.parent
DIRECTORY = SRC / "directory"
OUT_ROOT = SRC / "dist" / "directory"
OUT = OUT_ROOT / "magos"
NEW = OUT_ROOT / "magos.new"
OLD = OUT_ROOT / "magos.old"
TEMPLATES = DIRECTORY / "templates"

COMMANDS = {
    "recon": "GitRecon", "analyze": "GitAnalyze", "recommend": "GitRecommend", "integrate": "GitIntegrate",
    "cleanup": "GitCleanup", "converge": "GitConverge", "sweep": "GitSweep",
}
REFERENCES = ["reconnaissance", "branch-strategy", "decision-matrix", "handoff-and-state", "design-rationale"]
ACCEPTED_SUFFIXES = {".md", ".json", ".png"}
MAX_TEXT_BYTES = 500 * 1024
MAX_FILE_BYTES = 256 * 1024
MAX_IMAGE_BYTES = 2 * 1024 * 1024
MAX_FILES = 512
BANNED = re.compile(r"magos_guard\.py|lane-split|installation\.md|pressure-tests|\bGitPlan\b|\bGitProtect\b|openai\.yaml|plugin\.yaml")
# The directory rejects a hook entry shown in any shipped file, so no file may name the guard's hook or its wiring.
HOOK_WIRING = re.compile(r"run-guard|PreToolUse|guard-setup|\"type\"\s*:\s*\"command\"")
# Intentional mentions: the README points at the full package on GitHub.
BANNED_ALLOWED_IN = {"README.md"}


class BuildError(Exception):
    pass


def read_source(rel):
    return (SRC / rel).read_text(encoding="utf-8")


def write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.replace("\r\n", "\n").encode("utf-8"))


def edit(text, old, new, count=1, where=""):
    found = text.count(old)
    if found != count:
        raise BuildError(f"{where}: expected {count} occurrence(s) of {old[:70]!r}, found {found}")
    return text.replace(old, new)


def line_index(lines, prefix, where, count=1):
    hits = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    if len(hits) != count:
        raise BuildError(f"{where}: expected {count} line(s) starting {prefix[:60]!r}, found {len(hits)}")
    return hits


def drop_lines(lines, prefix, where, count=1):
    hits = set(line_index(lines, prefix, where, count))
    return [line for i, line in enumerate(lines) if i not in hits]


def replace_line(lines, prefix, new, where):
    (i,) = line_index(lines, prefix, where)
    lines = list(lines)
    lines[i] = new if isinstance(new, str) else new(lines[i])
    return lines


def build_manifest():
    root_manifest = json.loads(read_source(".claude-plugin/plugin.json"))
    manifest = {
        "name": root_manifest["name"],
        "version": root_manifest["version"],
        "description": (
            "Multi-Agent Git Orchestrator (MAGOS): the orchestrator skill and seven explicit Git commands "
            "(GitRecon, GitAnalyze, GitRecommend, GitIntegrate, GitCleanup, GitConverge, GitSweep) that inspect, "
            "plan, integrate, clean up and converge branches and worktrees for coding agents. "
            "Instructions only: no hooks, scripts or servers."
        ),
        "author": root_manifest["author"],
        "repository": root_manifest["repository"],
        "license": root_manifest["license"],
        "keywords": root_manifest["keywords"],
    }
    return json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"


def build_root_skill():
    where = "SKILL.md"
    lines = read_source("SKILL.md").split("\n")
    lines = replace_line(lines, "compatibility:", 'compatibility: "Requires Git 2.30+ or harness-native workspace isolation; intended for Agent Skills-compatible coding agents."', where)
    for prefix, count in [("| `/GitPlan", 2), ("| `/GitProtect", 2), ("- `/GitPlan`", 2), ("- `/GitProtect`", 1),
                          ("- plan the new lane's files first", 1), ("In Codex, when the plugin offers", 1),
                          ("- delete a lane that holds an open guard claim", 1)]:
        lines = drop_lines(lines, prefix, where, count)
    lines = replace_line(lines, "All three hosts", "Install the package as the Claude Code plugin `magos`: the commands appear as `/magos:GitRecon` and so on, and the skills under `skills/` load with the plugin. Plugin hosts never load this root file as a skill, so the plugin carries `skills/git-orchestrator`, an entry skill with this description that reads this file. See `references/commands.md` **Host Adapter Contract** for argument passing and file resolution.", where)
    lines = replace_line(lines, "- All nine commands", lambda s: edit(s, "All nine commands", "All seven commands", where=where), where)
    lines = replace_line(lines, "10. **A lane's files", "10. **A lane's files are planned before the lane exists.** Before creating a branch or worktree, list the files the lane will own and compare them with the open branches and worktrees; a lane that overlaps another is split or sequenced first. Existing lanes are never stopped.", where)
    lines = replace_line(lines, "- create a branch or worktree without", "- bypass or edit repository safety configuration (`core.hooksPath`, `GIT_CONFIG_*`, `.git/hooks`) on your own: the user decides;", where)
    lines = replace_line(lines, "For planning lane files", lambda s: edit(s, "For planning lane files and the creation guard, read `references/lane-split.md`. ", "", where=where), where)
    return "\n".join(lines)


def build_commands_reference():
    where = "references/commands.md"
    lines = read_source("references/commands.md").split("\n")
    (cut_at,) = line_index(lines, "## 8. GitPlan", where)
    lines = lines[:cut_at]
    while lines and not lines[-1].strip():
        lines.pop()
    lines = drop_lines(lines, "The lane guard CLI", where)
    lines = drop_lines(lines, "9. When the lane guard is installed, run `magos_guard.py release", where)
    for prefix in ("| Codex |", "| Agent Plugins client |", "| Hermes |"):
        lines = drop_lines(lines, prefix, where)
    lines = replace_line(lines, "Host entry points are", "Host entry point: Claude Code `/GitRecon` (use the corresponding command name for the other six). Append the same arguments after the entry point.", where)
    lines = replace_line(lines, "- Codex adapters set", "- `git-integrate`, `git-cleanup`, `git-converge` and `git-sweep` refuse to write unless invoked explicitly.", where)
    lines = replace_line(lines, "- An installed package must contain", "- An installed package must contain `SKILL.md`, every file under `references/`, and every `skills/git-*/SKILL.md`, laid out exactly as in this folder, so that the relative paths above resolve.", where)
    text = "\n".join(lines)
    for old, new, count in [
        ("All nine commands", "All seven commands", 2),
        (" (marketplace install through `.claude-plugin/marketplace.json`, or a clone in `~/.claude/skills/magos`)", "", 1),
        (", `GitPlan` must not register a plan, create a branch or worktree, merge, or release a set (preview only), and `GitProtect` must not set or lift a protection (`--status` only).", ".", 1),
        ("`GitSweep` must not merge, delete, or push.", "and `GitSweep` must not merge, delete, or push.", 1),
        ("; when the lane guard is installed, add `magos_guard.py list` (open claims)", "", 1),
        ("; include the lane's guard manifest (`magos_guard.py list`) when the guard is installed", "", 1),
        ("; when the lane guard is installed, base lane advice on its open claims (`magos_guard.py list`)", "", 1),
        (", or holds an open lane-guard claim (`magos_guard.py list`: `planned` or `active`)", "", 1),
        (" (where the lane guard is armed, register the branch first with `magos_guard.py plan`, see `references/lane-split.md`)", "", 1),
        (" (where the lane guard is armed, register the branch first with `magos_guard.py plan`)", "", 1),
    ]:
        text = edit(text, old, new, count, where)
    return text + "\n"


def build_design_rationale():
    where = "references/design-rationale.md"
    text = read_source(where)
    text = edit(text, "(`plugin.json`, `.claude-plugin/plugin.json`, `plugin.yaml`, `SKILL.md` `metadata.version` and the lane guard's `GUARD_VERSION`)", "(`.claude-plugin/plugin.json` and `SKILL.md` `metadata.version`)", where=where)
    text = edit(text, " in this file, `pressure-tests.md`, and the tests name", " in this file name", where=where)
    text = edit(text, " (and `package/agent-plugin` checks it)", "", where=where)
    paragraphs = text.split("\n\n")
    kept = [p for p in paragraphs if not p.startswith("Some hosts show only a prefix.")]
    if len(kept) != len(paragraphs) - 1:
        raise BuildError(f"{where}: host-prefix paragraph not found exactly once")
    return "\n\n".join(kept)


WRITE_SKILL_TAIL = ", and Codex disables implicit selection for it through `agents/openai.yaml`; Hermes has no per-skill switch, so this rule applies there by instruction."


def build_skill(key):
    where = f"skills/git-{key}/SKILL.md"
    text = read_source(where)
    if key in ("cleanup", "converge", "integrate", "sweep"):
        text = edit(text, WRITE_SKILL_TAIL, ".", where=where)
    return text


def build_orchestrator():
    where = "skills/git-orchestrator/SKILL.md"
    text = read_source(where)
    text = edit(text, "(Git 2.36+ for the lane guard) ", "", where=where)
    return edit(text, "The nine explicit commands", "The seven explicit commands", where=where)


def check_output(root):
    problems = []
    text_bytes = 0
    files = [path for path in sorted(root.rglob("*")) if path.is_file()]
    if len(files) > MAX_FILES:
        problems.append(f"{len(files)} files, over {MAX_FILES}")
    for path in files:
        rel = path.relative_to(root).as_posix()
        size = path.stat().st_size
        if path.suffix.lower() not in ACCEPTED_SUFFIXES and rel != "LICENSE":
            problems.append(f"file type not accepted: {rel}")
        if path.suffix.lower() == ".png":
            if size > MAX_IMAGE_BYTES:
                problems.append(f"{rel}: image is {size} bytes, over {MAX_IMAGE_BYTES}")
            continue
        if size > MAX_FILE_BYTES:
            problems.append(f"{rel}: {size} bytes, over {MAX_FILE_BYTES}")
        text_bytes += size
        body = path.read_text(encoding="utf-8")
        if hit := HOOK_WIRING.search(body):
            problems.append(f"{rel}: hook wiring {hit.group(0)!r}")
        if rel not in BANNED_ALLOWED_IN and (hit := BANNED.search(body)):
            problems.append(f"{rel}: stale reference {hit.group(0)!r}")
        if path.suffix.lower() == ".json":
            json.loads(body)
    if text_bytes > MAX_TEXT_BYTES:
        problems.append(f"text is {text_bytes} bytes, over {MAX_TEXT_BYTES}")
    all_markdown = "".join(p.read_text(encoding="utf-8") for p in root.rglob("*.md"))
    for ref in sorted(set(re.findall(r"references/([a-z-]+\.md)", all_markdown))):
        if not (root / "references" / ref).exists() and ref not in ("installation.md", "lane-split.md"):
            problems.append(f"missing reference file: references/{ref}")
    if problems:
        raise BuildError("output check failed:\n  " + "\n  ".join(problems))
    return text_bytes


def build(root):
    write(root, ".claude-plugin/plugin.json", build_manifest())
    shutil.copyfile(SRC / ".claude-plugin/icon.png", root / ".claude-plugin/icon.png")
    shutil.copyfile(SRC / "LICENSE", root / "LICENSE")
    for key, name in COMMANDS.items():
        write(root, f"commands/{name}.md", read_source(f"commands/{name}.md"))
        write(root, f"skills/git-{key}/SKILL.md", build_skill(key))
    write(root, "skills/git-orchestrator/SKILL.md", build_orchestrator())
    write(root, "SKILL.md", build_root_skill())
    for ref in REFERENCES:
        if ref == "design-rationale":
            write(root, f"references/{ref}.md", build_design_rationale())
        else:
            write(root, f"references/{ref}.md", read_source(f"references/{ref}.md"))
    write(root, "references/commands.md", build_commands_reference())
    write(root, "README.md", (TEMPLATES / "README.md").read_text(encoding="utf-8"))


def main():
    for leftover in (NEW, OLD):
        if leftover.exists():
            shutil.rmtree(leftover)
    NEW.mkdir(parents=True)
    try:
        build(NEW)
        size = check_output(NEW)
    except Exception:
        shutil.rmtree(NEW, ignore_errors=True)
        raise
    # Swap: rename the old folder aside first, so a locked folder leaves everything untouched. Windows refuses the
    # rename while a shell sits inside the folder; then the verified new tree is synced over the old one in place.
    try:
        if OUT.exists():
            OUT.rename(OLD)
        NEW.rename(OUT)
        shutil.rmtree(OLD, ignore_errors=True)
    except PermissionError:
        sync_in_place(NEW, OUT)
        shutil.rmtree(NEW, ignore_errors=True)
    print(f"built {OUT} ({size} text bytes)")


def sync_in_place(source, target):
    wanted = {p.relative_to(source) for p in source.rglob("*") if p.is_file()}
    for path in sorted(target.rglob("*"), reverse=True):
        rel = path.relative_to(target)
        if path.is_file() and rel not in wanted:
            path.unlink()
        elif path.is_dir() and not any(path.iterdir()):
            path.rmdir()
    for rel in wanted:
        destination = target / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / rel, destination)


if __name__ == "__main__":
    try:
        main()
    except BuildError as error:
        sys.exit(f"build failed: {error}")

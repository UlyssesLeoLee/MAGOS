"""Build dist/directory/magos/, the instructions-only plugin folder for the plugin directory.

Run from anywhere: python directory/build_directory_package.py
The folder is generated and not tracked: a git clone of the repository must not carry a second copy of every skill
and a second plugin manifest (tests/codex/contracts, install-layout). dist/ is git-ignored.
Every edit is anchored on text, not on line numbers, and fails loudly when its anchor is missing or ambiguous.
The folder is built beside the old one and swapped in only after it passes its own checks.

Layout: the plugin directory takes skills, so everything Claude reads is under skills/. skills/git-orchestrator holds
the orchestrator (the package-root SKILL.md) and its references/; each command (commands/GitXxx.md in the package)
becomes the skill skills/git-xxx, invoked as /magos:git-xxx. No commands/, agents/ or other loadable folder ships.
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
ORCHESTRATOR = "skills/git-orchestrator"
# Files allowed outside skills/: the manifest, the icon, the readme and the license.
TOP_LEVEL_FILES = {".claude-plugin/plugin.json", ".claude-plugin/icon.png", "README.md", "LICENSE"}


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
            "Multi-Agent Git Orchestrator (MAGOS): the orchestrator skill and seven explicit Git command skills "
            "(git-recon, git-analyze, git-recommend, git-integrate, git-cleanup, git-converge, git-sweep) that inspect, "
            "plan, integrate, clean up and converge branches and worktrees for coding agents. "
            "Skills only: no hooks, scripts or servers."
        ),
        "author": root_manifest["author"],
        "repository": root_manifest["repository"],
        "license": root_manifest["license"],
        "keywords": root_manifest["keywords"],
    }
    return json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"


def build_orchestrator_skill():
    where = "SKILL.md"
    lines = read_source("SKILL.md").split("\n")
    lines = replace_line(lines, "name:", "name: git-orchestrator", where)
    lines = replace_line(lines, "compatibility:", 'compatibility: "Requires Git 2.30+ or harness-native workspace isolation; intended for Agent Skills-compatible coding agents."', where)
    for prefix, count in [("| `/GitPlan", 2), ("| `/GitProtect", 2), ("- `/GitPlan`", 2), ("- `/GitProtect`", 1),
                          ("- plan the new lane's files first", 1), ("In Codex, when the plugin offers", 1),
                          ("- delete a lane that holds an open guard claim", 1)]:
        lines = drop_lines(lines, prefix, where, count)
    lines = replace_line(lines, "All three hosts", "Install the package as the Claude Code plugin `magos`. This skill is `magos:git-orchestrator`, and the `references/` files it names sit in the `references/` folder next to this file. Each explicit command is a skill of the same plugin: `/magos:git-recon` runs `/GitRecon`, `/magos:git-analyze` runs `/GitAnalyze`, and so on for the other five; every command name in this file and in `references/commands.md` maps that way. See `references/commands.md` **Host Adapter Contract** for argument passing.", where)
    lines = replace_line(lines, "| Canonical command | Claude Code | Hermes | Codex |", "| Canonical command | Claude Code plugin skill |", where)
    lines = replace_line(lines, "|---|---|---|---|", "|---|---|", where)
    for key, name in COMMANDS.items():
        lines = replace_line(lines, f"| `/{name}` | `/{name}` |", f"| `/{name}` | `/magos:git-{key}` |", where)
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
    lines = replace_line(lines, "Host entry points are", "Host entry point: the Claude Code skill `/magos:git-recon` for `/GitRecon` (use the corresponding `/magos:git-*` skill for the other six). Append the same arguments after the entry point.", where)
    lines = replace_line(lines, "| Claude Code |", "| Claude Code | `skills/git-*/SKILL.md`, invoked as `/magos:git-recon`, `/magos:git-analyze` and so on by the `magos` plugin | `$ARGUMENTS` in the skill | loading the orchestrator skill `magos:git-orchestrator`, whose `references/` folder holds this file |", where)
    lines = drop_lines(lines, "- `skills/` adapters must not read `commands/*.md`", where)
    lines = replace_line(lines, "- Codex adapters set", "- `git-integrate`, `git-cleanup`, `git-converge` and `git-sweep` set `disable-model-invocation: true`: they run only when the user invokes them.", where)
    lines = replace_line(lines, "- An installed package must contain", "- An installed plugin must contain every `skills/git-*/SKILL.md` and every file under `skills/git-orchestrator/references/`, laid out exactly as shipped.", where)
    text = "\n".join(lines)
    for old, new, count in [
        ("All nine commands", "All seven commands", 2),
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


STEP_ONE = "1. Load the orchestrator skill with the Skill tool."
FRONTMATTER_KEYS = ("description", "argument-hint", "disable-model-invocation")


def build_command_skill(key, name):
    """commands/<name>.md as the skill skills/git-<key>: same instructions, loaded through magos:git-orchestrator."""
    where = f"commands/{name}.md"
    text = read_source(where).replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise BuildError(f"{where}: no frontmatter")
    head, body = text[4:].split("\n---\n", 1)
    fields = {}
    for line in head.split("\n"):
        field, _, value = line.partition(": ")
        if field not in FRONTMATTER_KEYS:
            raise BuildError(f"{where}: unexpected frontmatter line {line[:60]!r}")
        fields[field] = value
    if "description" not in fields:
        raise BuildError(f"{where}: no description")
    skill = f"git-{key}"
    front = [f"name: {skill}"] + [f"{field}: {fields[field]}" for field in FRONTMATTER_KEYS if field in fields]
    lines = body.split("\n")
    lines = replace_line(lines, f"Usage: `/{name}", lambda s: edit(s, f"`/{name}", f"`/magos:{skill}", where=where), where)
    lines = replace_line(lines, "Examples: ", lambda s: s.replace(f"`/{name}", f"`/magos:{skill}"), where)
    lines = replace_line(lines, STEP_ONE, f"1. Load the orchestrator skill `magos:git-orchestrator` with the Skill tool and follow it; the `references/` files it names are in its own `references/` folder. In this plugin `/{name}` is invoked as `/magos:{skill}`. Only if the skill cannot be loaded at all, tell the user, then continue read-only only: report observations, but do not mutate branches, worktrees, refs, or history.", where)
    return "---\n" + "\n".join(front) + "\n---\n" + "\n".join(lines)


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
        if rel not in TOP_LEVEL_FILES and not rel.startswith("skills/"):
            problems.append(f"outside skills/: {rel}")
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
        if not (root / ORCHESTRATOR / "references" / ref).exists() and ref not in ("installation.md", "lane-split.md"):
            problems.append(f"missing reference file: references/{ref}")
    for path in root.rglob("*.md"):
        if "../" in path.read_text(encoding="utf-8"):
            problems.append(f"{path.relative_to(root).as_posix()}: path that leaves its skill ('../')")
    if problems:
        raise BuildError("output check failed:\n  " + "\n  ".join(problems))
    return text_bytes


def build(root):
    write(root, ".claude-plugin/plugin.json", build_manifest())
    shutil.copyfile(SRC / ".claude-plugin/icon.png", root / ".claude-plugin/icon.png")
    shutil.copyfile(SRC / "LICENSE", root / "LICENSE")
    write(root, f"{ORCHESTRATOR}/SKILL.md", build_orchestrator_skill())
    for ref in REFERENCES:
        if ref == "design-rationale":
            write(root, f"{ORCHESTRATOR}/references/{ref}.md", build_design_rationale())
        else:
            write(root, f"{ORCHESTRATOR}/references/{ref}.md", read_source(f"references/{ref}.md"))
    write(root, f"{ORCHESTRATOR}/references/commands.md", build_commands_reference())
    for key, name in COMMANDS.items():
        write(root, f"skills/git-{key}/SKILL.md", build_command_skill(key, name))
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
